"""My Gold Vault page."""
from registry import page, DOMAIN, BRAND

VAULT_DOOR = '''<svg class="vdoor anim" viewBox="0 0 400 400" role="img" aria-label="Gold vault">
<defs><radialGradient id="vdg" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#F7E3A6"/><stop offset=".45" stop-color="#C9A24B"/><stop offset="1" stop-color="#5B4512"/></radialGradient>
<linearGradient id="vds" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B2822"/><stop offset="1" stop-color="#0F0E0C"/></linearGradient></defs>
<circle cx="200" cy="200" r="190" fill="url(#vds)" stroke="#3A362E" stroke-width="2"/>
<circle cx="200" cy="200" r="160" fill="none" stroke="url(#vdg)" stroke-width="18"/>
<g class="vd-bolts">''' + "".join(f'<circle cx="{200 + 175 * __import__("math").cos(a * 3.14159 / 6):.1f}" cy="{200 + 175 * __import__("math").sin(a * 3.14159 / 6):.1f}" r="6" fill="#C9A24B"/>' for a in range(12)) + '''</g>
<g class="vd-dial"><circle cx="200" cy="200" r="96" fill="url(#vdg)"/><circle cx="200" cy="200" r="74" fill="#1C1A16"/>
''' + "".join(f'<line x1="{200 + 80 * __import__("math").cos(a * 3.14159 / 20):.1f}" y1="{200 + 80 * __import__("math").sin(a * 3.14159 / 20):.1f}" x2="{200 + 90 * __import__("math").cos(a * 3.14159 / 20):.1f}" y2="{200 + 90 * __import__("math").sin(a * 3.14159 / 20):.1f}" stroke="#0F0E0C" stroke-width="3"/>' for a in range(40)) + '''
<path d="M200 140v40M200 220v40M140 200h40M220 200h40" stroke="#C9A24B" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="200" r="16" fill="#E4C77F"/></g>
<g class="vd-glint"><path d="M80 120 A150 150 0 0 1 150 60" fill="none" stroke="#FFF3CE" stroke-width="5" stroke-linecap="round" opacity=".55"/></g>
</svg>'''

body = f'''<div id="vault" class="vault">
<section class="v-hero"><div class="wrap v-hero-grid">
<div><p class="v-kicker"><span class="v-live-dot"></span><span data-i18n="live">Live</span></p>
<h1 data-v="title">My Gold Vault</h1>
<p class="lede" data-v="sub">Add each piece of gold you own. See what it is worth today, piece by piece and in total.</p>
<div class="v-cta"><button type="button" class="btn v-big" data-add data-v="add">Add a piece of gold</button><button type="button" class="btn btn-ghost" data-example data-v="try_ex">See an example</button></div></div>
<div class="v-door-wrap">{VAULT_DOOR}</div>
</div></section>

<section class="v-main"><div class="wrap">
<div id="v-example" class="v-exbar" hidden><span data-v="example"></span><button type="button" class="btn" data-clear-ex data-v="clear_ex"></button></div>

<div id="v-empty" class="v-empty"><div class="v-empty-art" aria-hidden="true"><svg viewBox="0 0 80 72"><defs><linearGradient id="ve" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7E3A6"/><stop offset="1" stop-color="#8E6A22"/></linearGradient></defs><ellipse cx="40" cy="42" rx="27" ry="23" fill="none" stroke="url(#ve)" stroke-width="9"/></svg></div>
<h2 data-v="empty_t">Your vault is empty</h2><p data-v="empty_b">Add your first piece. It takes five quick questions.</p>
<button type="button" class="btn v-big" data-add data-v="add">Add a piece of gold</button></div>

<div id="v-dash" class="v-dash" hidden>
<div class="v-row1">
<div class="v-total-card"><div class="v-glow" aria-hidden="true"></div>
<p class="v-lbl"><span data-v="total">Your gold is worth</span> <span id="v-live" class="v-live" hidden><i></i><span data-i18n="live">Live</span></span></p>
<div id="v-total" class="v-total">…</div>
<p class="v-basis" id="v-basis"></p>
<p id="v-change" class="v-change"></p>
<p id="v-gain" class="v-change" hidden></p>
<div class="v-stats"><div><span data-v="pure">Pure gold</span><b id="v-pure"></b></div><div><span data-v="weight_total">Total weight</span><b id="v-weight"></b></div><div><span>&nbsp;</span><b id="v-count"></b></div></div>
<button type="button" class="btn v-add2" data-add data-v="add">Add a piece of gold</button>
</div>
<div class="v-card v-compare-card"><div id="v-compare" class="v-compare"></div></div>
</div>

<div id="v-items" class="v-items"></div>

<div class="v-row3">
<div class="v-card"><h3 data-v="by_item">Value by piece</h3><div class="v-donut-wrap"><div id="v-donut" class="v-donut"></div><ul id="v-legend" class="v-legend"></ul></div></div>
<div class="v-card"><h3 data-v="by_karat">Value by karat</h3><div id="v-karats" class="v-karats"></div></div>
<div class="v-card v-zakat-card"><h3 data-v="zakat">Zakat</h3><div id="v-zakat"></div></div>
</div>

<div class="v-card v-hist-card"><div class="v-hist-head"><h3 data-v="history">Your gold over time</h3><span id="v-hist-chg"></span></div><p class="v-note" id="v-hist-note"></p><div id="v-hist" class="v-hist"></div></div>
<p id="v-src" class="v-src"></p>
</div>

<div id="v-account" class="v-card v-account"></div>
</div></section>

<div id="v-wizard" class="vw" hidden role="dialog" aria-modal="true" aria-labelledby="vw-title">
<div class="vw-card"><div class="vw-head"><span class="vw-step" id="vw-title"></span><button type="button" class="vw-close" aria-label="Close">×</button></div>
<div class="vw-bar"><i></i></div>
<div class="vw-body"></div>
<div class="vw-foot"><button type="button" class="btn btn-ghost vw-back" data-v="back">Back</button><span><button type="button" class="btn btn-ghost vw-skip" data-v="skip" hidden>Skip</button> <button type="button" class="btn vw-next" data-v="next">Next</button></span></div>
</div></div>
</div>
<script src="{{VAULT_JS}}" defer></script>'''

page("/my-gold/", "My Gold Vault: what your gold is worth today",
     "Add your gold jewellery, coins and bars in your own units, like vori, tola or grams, and see live value per piece and in total, in your language.",
     body, schema=[{"@context": "https://schema.org", "@type": "WebApplication", "@id": DOMAIN + "/my-gold/#app", "name": "My Gold Vault", "url": DOMAIN + "/my-gold/", "publisher": {"@id": DOMAIN + "/#org"},
                    "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                    "description": "Personal gold dashboard: value of each piece and total, in local units and currency, with local jewellers' rates where available."}],
     crumbs=[(None, "My Gold Vault")], nav="vault", priority="1.0")
