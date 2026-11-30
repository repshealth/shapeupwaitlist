"""Draft of the post-Black-Friday homepage: the old (standard) homepage, recoloured blue and white.
Builds homepage-draft.html from homepage-standard.html. Run: python3 scripts/build_home_draft.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
t = (ROOT / 'homepage-standard.html').read_text()

# reuse the photo hero CSS (Gabby in the blue set) from the Black Friday build
bf = (ROOT / 'scripts' / 'build_bf_home.py').read_text()
PHOTO_CSS = re.search(r'PHOTO_CSS = """(.*?)"""', bf, re.S).group(1)

t = t.replace('<title>Shape Up with Gabby |', '<title>DRAFT homepage | Shape Up with Gabby |', 1)

# hero: photo of Gabby in the blue set, phones on top
t = t.replace('<section class="su-hero" id="top">',
  '<section class="su-hero bf-photo" id="top">\n  <div class="bf-photo-bg"><picture><source media="(max-width:640px)" srcset="images/bf-hero-studio-tall.webp"><img src="images/bf-hero-studio-wide.webp" alt="Gabby sitting on a box in a blue Shape Up set" fetchpriority="high"></picture></div>', 1)
t = t.replace('      <img class="su-hero-gabby" src="images/img-10.webp" alt="Gabby, founder of Shape Up">\n', '', 1)

# Meet Gabby: swap the orange-outfit photo for the blue one
t = t.replace('<img src="images/img-40.webp" alt="Gabby, Level 3 personal trainer and nutrition coach">',
              '<img src="images/img-24.webp" alt="Gabby, Level 3 personal trainer and nutrition coach">', 1)

t = t.replace('#F4E3A8', '#CFE6FA').replace('#e4d6a8', '#CFE6FA').replace('background:#FFFBEF', 'background:#fff').replace('rgba(180,150,60,.12)', 'rgba(46,143,214,.14)')
# hard-coded yellow/cream in SVG waves and ticker sparks
t = t.replace('fill="#FDE08D"', 'fill="#EAF4FE"').replace('fill="#FFF7DD"', 'fill="#EAF4FE"')
t = t.replace('.su-ticker-track .spark{color:#FFE08A;', '.su-ticker-track .spark{color:#fff;')

THEME = """
/* ===== DRAFT theme: blues and white only ===== */
:root{--su-yellow:#D6ECFD;--su-cream:#EAF4FE;--su-blue-deep:#2E8FD6;--su-sky:#EAF4FE;--su-sky2:#D6ECFD}
.su-hero{background:linear-gradient(180deg,#fff 0%,#EAF4FE 100%)}
.su-nav{background:rgba(255,255,255,.94);box-shadow:0 6px 24px rgba(46,143,214,.14)}
.su-btn--yellow{background:var(--su-blue);color:#fff}
.su-btn--outline{border-color:var(--su-blue);color:var(--su-blue-deep)}
.su-burger{background:var(--su-blue)}
.su-burger span,.su-burger span::before,.su-burger span::after{background:#fff}
.su-ticker::before{background:var(--su-sky2)}
.su-plan .day{background:var(--su-sky2);color:var(--su-blue-deep)}
.su-plan--pop{background:var(--su-blue);border-color:var(--su-blue);color:#fff}
.su-plan--pop *{color:#fff}
.su-plan--pop .badge{background:var(--su-blue-deep);color:#fff}
.su-plan--pop .day{background:#fff;color:var(--su-blue-deep)}
.su-plan--pop .su-btn,.su-plan--pop .su-btn *{background:#fff;color:var(--su-blue-deep)!important;border-color:#fff}
.su-tag{background:var(--su-blue);color:#fff}
.su-arrow{border-color:var(--su-blue);color:var(--su-blue-deep)}
.su-arrow:hover{background:var(--su-blue);color:#fff}
.su-pcard-more{border-bottom-color:var(--su-blue)}
.su-oneoff-btn .su-btn:hover{background:var(--su-blue);border-color:var(--su-blue);color:#fff}
.su-story{background:var(--su-sky)}
.lbl.b{background:#fff;color:var(--su-ink)}
.su-gabby-ph .note{background:var(--su-blue);color:#fff}
.su-faq-side a{border-bottom-color:var(--su-blue)}
.su-footer{background:var(--su-sky)}
.su-stars,.su-review .stars,.su-story .stars{color:var(--su-blue)}
.su-compare .su-btn--yellow,.su-cta-band .su-btn--yellow{background:#fff;color:var(--su-blue-deep)}
.draft-flag{position:fixed;left:12px;bottom:12px;z-index:95;background:var(--su-blue-deep);color:#fff;font:700 11px/1 Poppins,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:8px 12px;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.18)}
"""
i = t.rindex('</style>'); t = t[:i] + PHOTO_CSS + THEME + t[i:]
j = t.rindex('</body>'); t = t[:j] + '<div class="draft-flag">Draft homepage</div>\n' + t[j:]
assert '<meta name="robots" content="noindex">' in t
(ROOT / 'homepage-draft.html').write_text(t)
print('wrote homepage-draft.html', len(t))
