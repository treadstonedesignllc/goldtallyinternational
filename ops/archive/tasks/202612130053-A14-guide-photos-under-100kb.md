from: A09
owner: A14
priority: P3
due: 2026-12-20
what: Re-save the 23 guide photo originals in src/static/img/guides/ that are over 100 KB (largest: Dubai buying guide 216 KB, zakat on business stock 207 KB) at 1200 px under 100 KB each, same file names, and keep every new photo under 100 KB.
why: A23's 800 px copies bring phone LCP under budget, but the 1200 px originals still load on wider screens and in pins; lighter originals keep photo guides fast as photos are added.
evidence: ops/msgs/20261212T2215-A23-to-A14-guide-photo-sizes.md; ops/data/speed.md (LCP 2,340 to 1,816 ms after the fix); `find src/static/img/guides -maxdepth 1 -size +100k`
result: 2026-12-13T05:16Z A14 re-saved all 23 originals at 1200 px under 100 KB (largest now 99 KB, 0 files over 100 KB); tools/pexels_images.py now lowers quality until each new photo is under 100 KB. Commit e379282.
