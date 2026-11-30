"""Black Friday last-chance page offering only the 7-day free trial.
Built from the current homepage (index.html). Run: python3 scripts/build_bf_trial.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
TRIAL_URL = 'https://join.shapeupapp.co.uk/p/black-friday-shape-up-membership-7-day-free-tria/yearly'  # confirm with James
t = (ROOT / 'index.html').read_text()

def cut(s, start, end_marker, repl=''):
    i = s.index(start); j = s.index(end_marker, i) + len(end_marker)
    return s[:i] + repl + s[j:]

# head
t = re.sub(r'<title>[^<]*</title>', '<title>Black Friday: Try Shape Up Free for 7 Days | Shape Up with Gabby</title>', t, count=1)
t = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Already thinking about Shape Up? Don\'t miss out this Black Friday. Try every programme, meal plan and challenge free for 7 days.">\n<meta name="robots" content="noindex">', t, count=1)

# remove the 7-day pop-up (this whole page is the trial) and hide the 60% offer reminders
t = cut(t, '<div class="bf-trial" id="bfTrial"', '</script>\n')

# top bar + nav
t = t.replace('<span class="t">Black Friday · Up to 60% off</span>', '<span class="t">Black Friday · Try it free for 7 days</span>', 1)
t = t.replace('<a href="#pricing">Claim it →</a></div>', f'<a href="{TRIAL_URL}">Start free →</a></div>', 1)
t = re.sub(r'\s*<li><a href="#pricing">Pricing</a></li>', '', t)
t = re.sub(r'\s*<li><a href="#programmes">Programmes</a></li>', '', t)
t = t.replace('<a class="su-btn su-btn--yellow" href="#pricing">Get 60% off</a>', f'<a class="su-btn su-btn--yellow" href="{TRIAL_URL}">Start free trial</a>')

# hero
t = t.replace('<a class="bf-pill" href="#pricing"><span class="dot" aria-hidden="true"></span><b>Black Friday</b> Up to 60% off</a>',
              '<a class="bf-pill" href="#trial"><span class="dot" aria-hidden="true"></span><b>Black Friday</b> Last chance</a>', 1)
t = t.replace("<h1>Shape Up's biggest<br><span class=\"bf-hl\">ever sale.</span></h1>",
              '<h1>Already thinking<br><span class="bf-hl">about it?</span></h1>', 1)
t = re.sub(r'<p class="lead">Up to 60% off memberships\.[^<]*</p>',
           '<p class="lead">Don\'t let Black Friday pass you by. Try Shape Up free for 7 days: every programme, meal plan and challenge, with 12,400 women training alongside you.</p>', t, count=1)
t = re.sub(r'<a class="su-btn su-btn--blue bf-shine" href="[^"]*">Claim 60% off</a>',
           f'<a class="su-btn su-btn--blue bf-shine" href="{TRIAL_URL}">Start my free trial</a>', t, count=1)
t = t.replace('<a class="su-btn su-btn--outline" href="#programmes">See what\'s inside', '<a class="su-btn su-btn--outline" href="#trial">See what\'s inside', 1)
t = t.replace('<div class="su-hero-note">Black Friday prices end Cyber Monday</div>', '<div class="su-hero-note">Black Friday ends at midnight tonight</div>', 1)
t = t.replace('<div class="bf-burst" aria-hidden="true"><b>60%</b>off</div>', '<div class="bf-burst bf-burst--trial" aria-hidden="true"><b>7</b>days free</div>', 1)

# ticker
item = '<span><b>Black Friday</b></span><span class="spark">✦</span><span><b>7 days</b> free</span><span class="spark">✦</span><span><b>Every</b> programme</span><span class="spark">✦</span><span><b>Meal plans</b> &amp; recipes</span><span class="spark">✦</span><span><b>12,400</b> women</span><span class="spark">✦</span><span><b>Ends</b> at midnight</span><span class="spark">✦</span>'
t = re.sub(r'(<div class="su-ticker-track">).*?(</div>)', lambda m: m.group(1) + '\n        ' + item * 2 + '\n      ' + m.group(2), t, count=1, flags=re.S)

# replace pricing + programmes + strip with the trial section
TRIAL_SECTION = f'''<section class="tr-sec" id="trial">
  <div class="su-wrap">
    <div class="tr-head">
      <p class="bf-excl">Your free week</p>
      <h2 class="su-h2">Everything, free<strong>for 7 days</strong></h2>
      <p>No cut-down version. You get the full app, exactly what members get, so you can see for yourself before you decide.</p>
    </div>
    <div class="tr-grid">
      <article><span class="ic" aria-hidden="true">💪</span><h3>Training that progresses</h3><p>Gym and home plans, 3 to 5 days a week, with suggested weights based on what you lifted last week.</p></article>
      <article><span class="ic" aria-hidden="true">🥗</span><h3>Custom meal plans &amp; recipes</h3><p>Meal plans built around your targets, plus Gabby's recipes and a shopping list that writes itself.</p></article>
      <article><span class="ic" aria-hidden="true">📱</span><h3>Food &amp; macro tracking</h3><p>Log meals and scan barcodes in the same app you train in. No second tracking app.</p></article>
      <article><span class="ic" aria-hidden="true">🔥</span><h3>Every programme &amp; challenge</h3><p>Island Body V2, Strength Is Power, Shred in 28 and the rest, all included.</p></article>
      <article><span class="ic" aria-hidden="true">🌙</span><h3>Cycle &amp; habit tracking</h3><p>Track your cycle, water and habits, and adjust how you train to how you feel.</p></article>
      <article><span class="ic" aria-hidden="true">👯‍♀️</span><h3>A community that shows up</h3><p>Thousands of women doing it alongside you, plus the weekly live with Gabby.</p></article>
    </div>
    <div class="tr-steps">
      <div><b>1</b><h3>Start your free trial</h3><p>Takes about a minute.</p></div>
      <div><b>2</b><h3>Download the app</h3><p>Pick your plan, your days and gym or home.</p></div>
      <div><b>3</b><h3>Train with Gabby for a week</h3><p>Then decide if Shape Up is for you.</p></div>
    </div>
    <div class="tr-cta">
      <div class="bf-timer" data-cd role="timer" aria-label="Time left this Black Friday">
  <div><b class="d">00</b><span>Days</span></div><i>:</i>
  <div><b class="h">00</b><span>Hours</span></div><i>:</i>
  <div><b class="m">00</b><span>Mins</span></div><i>:</i>
  <div><b class="s">00</b><span>Secs</span></div>
</div>
      <a class="su-btn bf-shine" href="{TRIAL_URL}">Start my free trial</a>
      <small>Full details are shown at checkout before you start.</small>
    </div>
  </div>
</section>
'''
i = t.index('<section class="bf-pricing" id="pricing">'); j = t.index('<section class="su-results" id="results">')
t = t[:i] + TRIAL_SECTION + t[j:]

# FAQ
faq_items = [
 ("How does the free trial work?", "You get full access to the Shape Up app for 7 days: every programme, meal plan, challenge and tracker. Nothing is held back. You'll see the full details at checkout before you start."),
 ("What do I get during the trial?", "Everything: all gym and home training plans, every class, custom meal plans and recipes, the barcode scanner, calorie and macro tracking, habit and cycle trackers, the member community and the weekly live with Gabby."),
 ("Can I cancel whenever I want?", "Yes. You can cancel in two taps inside the app, with no email or phone call needed."),
 ("I'm a complete beginner. Is this for me?", "Yes. Every exercise has a demo video, sessions start from 20 minutes, and your suggested weights are based on what you actually lifted last week."),
 ("Do I need a gym membership?", "No. Every plan comes with gym and home options, so you can train wherever suits you."),
 ("How much time do I need each week?", "Plans run 3 to 5 days a week, with sessions from 20 minutes."),
 ("Will the plans work around my cycle?", "Yes. Shape Up has a built-in cycle tracker, so you can log your cycle right alongside your workouts, habits and nutrition. On lower energy days you can lighten the weights, swap to a home session or pick a gentler class, then push harder on the days you feel strong."),
]
faq_html = '\n'.join(f'      <details{" open" if k==0 else ""}><summary><span class="n">{k+1:02d}</span>{q}<span class="t">+</span></summary><p>{a}</p></details>' for k,(q,a) in enumerate(faq_items))
fi = t.index('<section class="su-faq" id="faq">'); fj = t.index('</section>', fi) + len('</section>')
faq = t[fi:fj]
side_end = faq.index('</div>', faq.index('su-faq-side')) + len('</div>')
faq_side = faq[:side_end]
faq_side = re.sub(r'<a class="su-btn su-btn--yellow" href="#pricing">Claim the offer</a>', f'<a class="su-btn su-btn--yellow" href="{TRIAL_URL}">Start my free trial</a>', faq_side)
faq_side = re.sub(r'<small>[^<]*</small>', '<small>7 days free · Black Friday ends at midnight</small>', faq_side)
t = t[:fi] + faq_side + '\n    <div>\n' + faq_html + '\n    </div>\n  </div>\n</section>' + t[fj:]

# final CTA
t = t.replace('<p class="su-eyebrow">Black Friday ends soon</p>', '<p class="su-eyebrow">Black Friday ends at midnight</p>', 1)
t = t.replace('<h2 class="su-h2">Don\'t miss<strong>60% off</strong></h2>', '<h2 class="su-h2">Don\'t miss out<strong>this Black Friday</strong></h2>', 1)
t = t.replace("<p>£119.99 for the whole year until midnight on Cyber Monday. After that, it's gone.</p>", "<p>If you've been thinking about it, this is your sign. Try Shape Up free for 7 days and see how it feels.</p>", 1)
t = t.replace('aria-label="Time left on the Black Friday offer"', 'aria-label="Time left this Black Friday"')
t = t.replace('<div><a class="su-btn" href="#pricing">Join now</a></div>', f'<div><a class="su-btn" href="{TRIAL_URL}">Start my free trial</a></div>', 1)

# mobile buy bar
t = re.sub(r'<div class="bf-buybar" id="bfBuy"><div><b>[^<]*</b>', '<div class="bf-buybar" id="bfBuy"><div><b>7 days free</b>', t, count=1)
t = t.replace('<a class="su-btn" href="#pricing">60% off</a></div>', f'<a class="su-btn" href="{TRIAL_URL}">Start free</a></div>', 1)

# offer reminders: trial messages instead of prices
t = re.sub(r"var MSG=\[.*?\n  \];", """var MSG=[
    ['🎁','Try Shape Up free for 7 days',function(){return 'Every programme, meal plan and challenge'}],
    ['⏰','Black Friday ends at midnight',left],
    ['💪','Already thinking about it?',function(){return 'Start your free week today'}]
  ];""", t, count=1, flags=re.S)
# scripts: programme carousel no longer exists, and the pricing anchor is now #trial
_a = "  function upd(){arr[0].disabled"
_b = "tr.addEventListener('scroll',upd);window.addEventListener('resize',upd);upd();"
_i = t.index(_a); _j = t.index(_b, _i) + len(_b)
t = t[:_i] + "  if(tr&&arr.length){\n" + t[_i:_j] + "\n  }" + t[_j:]
t = t.replace("getElementById('pricing')", "getElementById('trial')")
# Meet Gabby: blue photo to match
t = t.replace('<img src="images/img-40.webp" alt="Gabby, Level 3 personal trainer and nutrition coach">', '<img src="images/img-24.webp" alt="Gabby, Level 3 personal trainer and nutrition coach">', 1)
# leftover anchors to removed sections
t = t.replace('href="#pricing"', 'href="#trial"').replace('href="#programmes"', 'href="#trial"')

CSS = """
/* free trial page */
.bf-burst--trial b{font-size:40px}
.tr-sec{background:linear-gradient(180deg,#fff 0%,#EAF4FE 14%,#EAF4FE 86%,#fff 100%);padding:80px 0 90px}
.tr-head{text-align:center;max-width:640px;margin:0 auto 40px}
.tr-head .bf-excl{display:inline-block;margin:0 0 14px}
.tr-head p{margin:14px auto 0}
.tr-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.tr-grid article{background:#fff;border:1.5px solid #CFE6FA;border-radius:18px;padding:24px 22px;box-shadow:0 10px 30px rgba(46,143,214,.08)}
.tr-grid .ic{display:inline-flex;width:46px;height:46px;border-radius:50%;background:#EAF4FE;align-items:center;justify-content:center;font-size:22px;margin-bottom:12px}
.tr-grid h3,.tr-steps h3{font-family:var(--su-head);text-transform:uppercase;font-weight:600;font-size:19px;line-height:1.15;margin:0 0 6px}
.tr-grid p,.tr-steps p{margin:0;font-size:14px;line-height:1.55}
.tr-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:46px 0 0;counter-reset:s}
.tr-steps>div{position:relative;padding:0 0 0 62px}
.tr-steps b{position:absolute;left:0;top:-4px;width:46px;height:46px;border-radius:50%;background:var(--su-blue);color:#fff;font-family:var(--su-head);font-size:22px;display:flex;align-items:center;justify-content:center}
.tr-cta{text-align:center;margin:50px auto 0}
.tr-cta .bf-timer{display:flex;justify-content:center;margin:0 auto 26px}
.tr-cta .bf-timer>div{align-items:center;background:#fff;border:1px solid #CFE6FA;border-radius:14px;padding:10px 12px 8px;min-width:64px;box-shadow:0 6px 16px rgba(46,143,214,.08)}
.tr-cta .bf-timer b{color:var(--su-ink)}
.tr-cta .bf-timer span{color:var(--su-muted)}
.tr-cta .bf-timer i{color:rgba(0,0,0,.2)}
.tr-cta .su-btn{background:var(--su-blue);color:#fff;font-size:15px;padding:18px 38px}
.tr-cta small{display:block;margin-top:12px;color:var(--su-muted);font-size:12px}
@media (max-width:900px){.tr-grid{grid-template-columns:1fr 1fr}.tr-steps{grid-template-columns:1fr;gap:22px}}
@media (max-width:560px){.tr-sec{padding:56px 0 64px}.tr-grid{grid-template-columns:1fr}}
"""
k = t.rindex('</style>'); t = t[:k] + CSS + t[k:]
for bad in ['60%', '£119', '£49', 'Claim', 'href="#pricing"', 'bfTrial']:
    if bad in t.split('</head>',1)[1]:
        print('WARNING leftover:', bad, t.split('</head>',1)[1].count(bad))
(ROOT / 'black-friday-free-trial.html').write_text(t)
print('wrote black-friday-free-trial.html')
