"""A23 (18 Dec 2026): inline only the CSS a page's template can use.

The whole site.css used to be inlined on every page (96 KB minified). Rules that can only ever match on
the My Gold vault pages, the Gold Market Signal pages or the homepage now go only to those pages.

How a rule is placed, conservatively:
- A class or id token "can appear" on a page if the page's HTML text contains it (class attributes, inline
  scripts, anything), or if a JS bundle the page loads contains it. Tokens in the shared bundle (gt, config)
  or built there by string joins ("u-" + x) can appear on every page.
- A selector needs all its class and id tokens (tokens inside :not, :is, :where are ignored, which only widens
  the set). A selector with no tokens matches everywhere, so its rule stays in the base.
- A rule goes to a template group only when every page it could match is in that group. Anything else stays
  in the base. @keyframes, @font-face and other at-rules always stay in the base.
Each page gets the original rules in their original order, filtered, so the cascade is unchanged.
"""
import re

GROUPS = ("vault", "signal", "home")


def _blocks(css):
    """Split minified CSS into top-level items: (prelude, body) for blocks; strings and nesting respected."""
    out, i, n = [], 0, len(css)
    while i < n:
        start, depth, q = i, 0, None
        prelude_end = None
        while i < n:
            c = css[i]
            if q:
                if c == "\\":
                    i += 1
                elif c == q:
                    q = None
            elif c in "\"'":
                q = c
            elif c == "{":
                if depth == 0:
                    prelude_end = i
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    i += 1
                    break
            elif c == ";" and depth == 0:
                i += 1
                break
            i += 1
        item = css[start:i]
        if prelude_end is None:
            out.append((item, None))
        else:
            out.append((css[start:prelude_end], css[prelude_end + 1:i - 1]))
    return out


def _split_selectors(sel):
    parts, depth, cur = [], 0, ""
    for c in sel:
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        if c == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += c
    parts.append(cur)
    return parts


def _strip_pseudo_args(sel):
    """Remove :not(...), :is(...), :where(...) contents (nested parentheses allowed)."""
    while True:
        m = re.search(r":(?:not|is|where|matches|-webkit-any)\(", sel)
        if not m:
            return sel
        j, depth = m.end(), 1
        while j < len(sel) and depth:
            depth += {"(": 1, ")": -1}.get(sel[j], 0)
            j += 1
        sel = sel[:m.start()] + sel[j:]


def _tokens(selector):
    s = _strip_pseudo_args(selector)
    s = re.sub(r"\[[^\]]*\]", "", s)
    return set(re.findall(r"[.#](-?[A-Za-z_][\w-]*)", s))


def _dynamic(text):
    """Class name pieces joined in code: 'class="chg chg-'+v gives prefix "chg-", v+"-up" gives suffix "-up"."""
    pre = set(re.findall(r"([\w-]*-)[\"'`]\s*\+", text)) | set(re.findall(r"([\w-]*-)\$\{", text))
    suf = set(re.findall(r"\+\s*[\"'`](-[\w-]*)", text)) | set(re.findall(r"\}(-[\w-]*)", text))
    return ({p for p in pre if len(p) > 1}, {x for x in suf if len(x) > 1})


def _built(token, dyn):
    pre, suf = dyn
    return any(token.startswith(p) for p in pre) or any(token.endswith(x) for x in suf)


class Splitter:
    def __init__(self, css, pages, bundles, shared_js):
        """pages: {path: html}; bundles: {bundle_name: (js_text, group)}; shared_js: text loaded on every page."""
        self.css, self.pages = css, pages
        self.all = frozenset(pages)
        self.group_pages = {g: frozenset() for g in GROUPS}
        self.page_bundles = {}
        for path, html in pages.items():
            self.page_bundles[path] = [b for b in bundles if b in html]
        for b, (_, g) in bundles.items():
            self.group_pages[g] = frozenset(p for p in pages if b in self.page_bundles[p])
        self.group_pages["home"] = frozenset(p for p in pages if p == "/")
        self.bundles, self.shared = bundles, shared_js
        words = lambda text: set(re.findall(r"[\w-]+", text))
        self.page_words = {p: words(h) for p, h in pages.items()}
        self.shared_words = words(shared_js)
        self.bundle_words = {b: words(js) for b, (js, _) in bundles.items()}
        self.shared_dyn = _dynamic(shared_js)
        self.bundle_dyn = {b: _dynamic(js) for b, (js, _) in bundles.items()}
        self.page_dyn = {p: _dynamic(h) for p, h in pages.items()}
        self.cache = {}

    def _token_pages(self, t):
        if t in self.cache:
            return self.cache[t]
        # same test as the regex (?<![\w-])token(?![\w-]): the token is one whole run of word characters and dashes
        if t in self.shared_words or _built(t, self.shared_dyn):
            r = self.all
        else:
            hit = {p for p, w in self.page_words.items() if t in w or _built(t, self.page_dyn[p])}
            for b in self.bundles:
                if t in self.bundle_words[b] or _built(t, self.bundle_dyn[b]):
                    hit |= {p for p in self.pages if b in self.page_bundles[p]}
            r = frozenset(hit)
        self.cache[t] = r
        return r

    def _rule_group(self, prelude):
        where = set()
        for sel in _split_selectors(prelude):
            toks = _tokens(sel)
            if not toks:
                return None
            ps = self.all
            for t in toks:
                ps = ps & self._token_pages(t)
            where |= ps
        if where == self.all:
            return None
        for g in ("home", "signal", "vault"):
            if where <= self.group_pages[g]:
                return g
        return None

    def _filter(self, css, groups, top=True):
        out = []
        for prelude, body in _blocks(css):
            if body is None:
                out.append(prelude)
                continue
            p = prelude.strip()
            if p.startswith("@media") or p.startswith("@supports"):
                inner = self._filter(body, groups, False)
                if inner:
                    out.append(prelude + "{" + inner + "}")
            elif p.startswith("@"):
                out.append(prelude + "{" + body + "}")
            else:
                key = ("g", prelude)
                if key not in self.cache:
                    self.cache[key] = self._rule_group(prelude)
                g = self.cache[key]
                if g is None or g in groups:
                    out.append(prelude + "{" + body + "}")
        return "".join(out)

    def css_for(self, path):
        groups = frozenset(g for g in GROUPS if path in self.group_pages[g])
        key = ("css", groups)
        if key not in self.cache:
            self.cache[key] = self._filter(self.css, groups)
        return self.cache[key]
