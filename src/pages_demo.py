from components import ARR, btn
from shared import PHONE, tel

WA = "Hi JoyPlan India, I'd like to book a demo."


def chips(name, opts, default=0):
    b = "".join(f'<button type="button" class="chip" aria-pressed="{"true" if i == default else "false"}">{o}</button>' for i, o in enumerate(opts))
    return f'<div class="chips" data-chips="{name}" role="group">{b}</div><input type="hidden" name="{name}" value="{opts[default]}">'


MAPS = "https://www.google.com/maps/search/?api=1&query="
BLR = "BL Commerce, 7th Cross Road, Dollar Layout, Stage 2, Bengaluru, Karnataka"
KZD = "Third Floor, CK Tower, Near Bismi Hypermarket, Kannur Rd, West Nadakkave, Vandipetta, Vellayil, Kozhikode, Kerala 673011"


def q(s):
    from urllib.parse import quote_plus
    return quote_plus(s.replace("Near Bismi Hypermarket, ", ""))


def body(h1_id="h1", contact=False):
    if contact:
        kicker = "Contact &middot; Bengaluru &middot; Kozhikode"
        h1 = 'Talk to <span class="hl-box"><span class="hl">JoyPlan</span></span> India.'
        lead = "Visit either office, email us, or book a free demo with the form."
    else:
        kicker = "Free &middot; live &middot; no obligation"
        h1 = 'Book your free <span class="hl-box"><span class="hl">JoyPlan</span></span> demo.'
        lead = "See the device and software working on a real floor plan: online, at our office, or at your site."
    steps = "" if contact else '''<div class="kv" style="width:100%">
        <div><span class="n">01</span><span><b>Tell us about your work</b><p>Three quick fields. One minute.</p></span></div>
        <div><span class="n">02</span><span><b>We call to fix a time</b><p>From the Bengaluru or Kozhikode team, whichever is nearer.</p></span></div>
        <div><span class="n">03</span><span><b>Measure, design, present: live</b><p>Bring a plan or a room you're working on.</p></span></div>
      </div>'''
    phone = f'<div class="panel"><span class="label">Phone</span><p><a href="{tel(PHONE)}">{PHONE}</a></p></div>' if PHONE else ""
    return f'''
<section class="hero dark grid-bg" aria-labelledby="{h1_id}" style="align-items:flex-start;padding-top:56px">
  <div class="glow o" style="width:700px;height:700px;right:-260px;bottom:-300px;opacity:.22"></div>
  <div class="wrap demo-grid{"" if contact else " book-first"}">
    <div class="hero-copy" data-enter style="gap:24px">
      {{{{CRUMBS}}}}
      <span class="kicker">{kicker}</span>
      <h1 class="h-xl" id="{h1_id}" style="font-size:clamp(44px,6vw,96px)">{h1}</h1>
      <p class="lead">{lead}</p>
      {steps}
      <div class="contact-cards" style="width:100%;margin-top:8px">
        <div class="panel"><span class="label">Head office &middot; Karnataka</span><p>{BLR}</p><p><a class="maplink" href="{MAPS}{q(BLR)}" target="_blank" rel="noopener">Open in Google Maps</a></p></div>
        <div class="panel"><span class="label">Kerala branch</span><p>{KZD}</p><p><a class="maplink" href="{MAPS}{q(KZD)}" target="_blank" rel="noopener">Open in Google Maps</a></p></div>
        <div class="panel"><span class="label">Email</span><p><a href="mailto:info@joyplanindia.com">info@joyplanindia.com</a></p></div>
        {phone}
      </div>
    </div>
    <div class="form-card rv">
      <form class="form" id="book" action="/lead.php" method="post" data-lead data-thanks="book-thanks" novalidate>
        <input type="hidden" name="form" value="book"><input type="hidden" name="nearest_team" value=""><input type="hidden" name="consent" value="yes"><input type="hidden" name="package" value="">
        <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="field full"><span class="lab" id="lab-int">I'm interested in</span>{chips("interest", ["Device + Software", "Software only", "Device only", "Business / studio"])}</div>
        <div class="field full"><span class="lab">My profession</span>{chips("profession", ["Interior designer", "Architect", "Civil engineer", "Modular kitchen", "Furniture designer", "Other"])}</div>
        <div class="field"><label for="b-name">Full name</label><input id="b-name" name="full_name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
        <div class="field"><label for="b-mob">Mobile number</label><input id="b-mob" name="mobile" type="tel" inputmode="tel" placeholder="+91" autocomplete="tel" required><span class="err">Enter a 10-digit Indian mobile number.</span></div>
        <div class="field"><label for="b-city">City</label><input id="b-city" name="city" placeholder="e.g. Kozhikode" autocomplete="address-level2" required><span class="err">Please enter your city.</span></div>
        <div class="field"><label for="b-fmt">Demo format</label><select id="b-fmt" name="demo_format"><option>Online (video call)</option><option>At a JoyPlan office</option><option>At my site / studio</option></select></div>
        <div class="field full"><label for="b-msg">Message (optional)</label><textarea id="b-msg" name="message" placeholder="Tell us about a current project"></textarea></div>
        <div class="full" style="display:grid;gap:10px"><button class="btn primary full" type="submit">Book my free demo{ARR}</button><a class="btn wa full" href="#" data-wa="{WA}">Prefer WhatsApp? Message us</a></div>
        <p class="form-msg full" role="alert"></p>
        <p class="tiny full" style="text-align:center">By sending this form you agree that JoyPlan India may contact you by phone, WhatsApp or email about your demo. We use these details only for that. <a href="/privacy/" style="text-decoration:underline">Privacy Policy</a></p>
      </form>
      <div class="thanks" id="book-thanks" role="status">
        <span class="kicker">Request received</span>
        <h2 class="h-m">Thank you, <span data-first></span>. Your demo request is in.</h2>
        <dl><dt>Interest</dt><dd data-sum="interest"></dd><dt>Profession</dt><dd data-sum="profession"></dd><dt>Format</dt><dd data-sum="demo_format"></dd><dt>Nearest team</dt><dd data-sum="nearest_team"></dd></dl>
        <p class="muted">We'll call you to confirm a time.</p>
        <div class="btns"><a class="btn primary" href="#" data-wa="{WA}">Continue on WhatsApp</a>{btn("Explore features", "/features/", "ghost", False)}<button class="btn ghost" type="button" data-reset="book">New enquiry</button></div>
      </div>
    </div>
  </div>
</section>'''


ORGS = [{"@context": "https://schema.org", "@type": "LocalBusiness", "name": "JoyPlan India, Bengaluru head office", "email": "info@joyplanindia.com", "address": {"@type": "PostalAddress", "streetAddress": "BL Commerce, 7th Cross Road, Dollar Layout, Stage 2", "addressLocality": "Bengaluru", "addressRegion": "Karnataka", "addressCountry": "IN"}},
        {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "JoyPlan India, Kerala branch", "email": "info@joyplanindia.com", "address": {"@type": "PostalAddress", "streetAddress": "Third Floor, CK Tower, Near Bismi Hypermarket, Kannur Rd, West Nadakkave, Vandipetta, Vellayil", "addressLocality": "Kozhikode", "addressRegion": "Kerala", "postalCode": "673011", "addressCountry": "IN"}}]

if PHONE:
    for o in ORGS:
        o["telephone"] = PHONE

THANKS = f'''
<section class="hero dark grid-bg" aria-labelledby="h1"><div class="glow o" style="width:600px;height:600px;right:-200px;top:-200px"></div>
<div class="wrap"><div class="hero-copy" data-enter><span class="kicker">Request received</span><h1 class="h-xl" id="h1">Thank you. Your demo request is in.</h1><p class="lead">A JoyPlan specialist from the nearest team will call you to fix a time. Prefer to talk now? Message us on WhatsApp.</p>
<div class="btns"><a class="btn primary" href="#" data-wa="{WA}">Continue on WhatsApp</a>{f'<a class="btn ghost" href="{tel(PHONE)}">Call {PHONE}</a>' if PHONE else ""}{btn("Explore features", "/features/", "ghost", False)}</div></div></div></section>'''

NOTFOUND = f'''
<section class="hero dark grid-bg" aria-labelledby="h1"><div class="glow o" style="width:600px;height:600px;right:-200px;top:-200px"></div>
<div class="wrap"><div class="hero-copy" data-enter><span class="kicker">Error 404</span><h1 class="h-xl" id="h1">This page doesn't exist.</h1><p class="lead">The link may be old or mistyped. Here's where most people go next.</p>
<div class="btns">{btn("Book a Free Demo", "/book-a-demo/")}{btn("See prices", "/packages/", "ghost", False)}{btn("Home", "/", "ghost", False)}</div></div></div></section>'''

PAGES = [
    {"path": "/book-a-demo/", "active": None, "nav_wa": True, "crumbs": [("Home", "/"), ("Book a demo", "/book-a-demo/")], "wa": WA,
     "title": "Book a Free JoyPlan Demo | Bengaluru &amp; Kozhikode",
     "desc": "Book a free live demo of the JoyPlan device and software, or talk to an expert on WhatsApp.", "ld": ORGS, "body": body()},
    {"path": "/contact/", "active": "/contact/", "nav_wa": True, "crumbs": [("Home", "/"), ("Contact", "/contact/")], "wa": WA,
     "title": "Contact JoyPlan India | Bengaluru &amp; Kozhikode",
     "desc": "Contact JoyPlan India in Bengaluru or Kozhikode, book a free demo or message us on WhatsApp.", "ld": ORGS, "body": body(contact=True)},
    {"path": "/book-a-demo/thank-you/", "active": None, "noindex": True, "thanks": True, "wa": WA, "title": "Thank you | JoyPlan India",
     "desc": "Your JoyPlan demo request is in.", "ld": [], "body": THANKS},
    {"path": "/404/", "active": None, "noindex": True, "wa": WA, "title": "Page not found | JoyPlan India",
     "desc": "This page doesn't exist.", "ld": [], "body": NOTFOUND},
]
