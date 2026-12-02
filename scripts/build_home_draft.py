"""The live homepage (index.html, formerly the draft) plus homepage-draft.html: the old homepage: the old (standard) homepage, recoloured blue and white.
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


# checkout: same products and links, designed like the Black Friday plan cards
ANNUAL = 'https://join.shapeupwithgabby.co.uk/p/shape-up-membership-7-day-free-trial/yearly'
QUARTER = 'https://join.shapeupwithgabby.co.uk/p/shape-up-membership/3-month'
MONTH = 'https://join.shapeupwithgabby.co.uk/p/shape-up-membership/monthly'
for u in (ANNUAL, QUARTER, MONTH): assert u in t
PLAN_HTML = f"""<div class="bf-plans">
      <article class="bf-plan bf-plan--main">
        <span class="bf-ribbon-wrap" aria-hidden="true"><span class="bf-ribbon">Save 34%</span></span>
        <span class="flag">Best value</span>
        <h3>Annual Membership</h3>
        <div class="price"><b>£199</b><span>a year</span></div>
        <span class="save">Save 34% · about 55p a day</span>
        <ul>
          <li>Every Shape Up programme, including Island Body V2 and Strength Is Power</li>
          <li>Custom workouts from Gabby &amp; the Shape Up team</li>
          <li>Meal plans, barcode scanner and calorie tracking</li>
          <li>Cycle and habit tracking, plus the community</li>
          <li>Access to all of Gabby's new programmes &amp; challenges</li>
        </ul>
        <a class="su-btn bf-shine" href="{ANNUAL}">Start free trial</a>
        <small>Starts with a 7-day free trial</small>
      </article>
      <article class="bf-plan">
        <span class="term">Quarterly</span>
        <h3>3 Months</h3>
        <div class="price"><b>£64.99</b><span>every 3 months</span></div>
        <span class="save">Save 13% · about 71p a day</span>
        <ul>
          <li>The full Shape Up app, same as annual</li>
          <li>Every programme and meal plan</li>
          <li>Cancel in two taps</li>
        </ul>
        <a class="su-btn" href="{QUARTER}">Start now</a>
        <small>Billed £64.99 every 3 months</small>
      </article>
      <article class="bf-plan">
        <span class="term">Monthly</span>
        <h3>1 Month</h3>
        <div class="price"><b>£24.99</b><span>per month</span></div>
        <span class="save">Rolling · about 82p a day</span>
        <ul>
          <li>The full Shape Up app, same as annual</li>
          <li>Every programme and meal plan</li>
          <li>Cancel in two taps</li>
        </ul>
        <a class="su-btn" href="{MONTH}">Start now</a>
        <small>Billed £24.99 every month</small>
      </article>
    </div>"""
_i = t.index('<div class="su-plans">'); _j = t.index('<ul class="su-ticks">', _i)
t = t[:_i] + PLAN_HTML + '\n    ' + t[_j:]
PLAN_CSS = (ROOT / 'scripts' / 'plan-cards.css').read_text() + """
.su-pricing .bf-plans{margin-top:40px}
.bf-plan--main h3{padding-right:56px}
@media (min-width:1101px){.bf-plan .price b{font-size:56px}.bf-plan--main .price b{font-size:68px}}
.su-pricing .su-ticks{margin-top:34px}
.bf-shine{position:relative;overflow:hidden}
"""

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
i = t.rindex('</style>'); t = t[:i] + PHOTO_CSS + PLAN_CSS + THEME + t[i:]
assert '<meta name="robots" content="noindex">' in t

# live homepage: no draft label, indexable, normal title
live = t.replace('<title>DRAFT homepage | Shape Up with Gabby |', '<title>Shape Up with Gabby |', 1)
live = live.replace('<meta name="robots" content="noindex">\n', '').replace('<meta name="robots" content="noindex">', '')
(ROOT / 'index.html').write_text(live)

# draft copy to keep experimenting on
j = t.rindex('</body>'); t = t[:j] + '<div class="draft-flag">Draft homepage</div>\n' + t[j:]
(ROOT / 'homepage-draft.html').write_text(t)
print('wrote index.html and homepage-draft.html')
