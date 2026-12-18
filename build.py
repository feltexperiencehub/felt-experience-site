#!/usr/bin/env python3
"""Generates the static pages. Content lives here; edit this, then run `python3 build.py`."""
import pathlib
ROOT = pathlib.Path(__file__).parent

import hashlib, html
def asset(path):
    """/assets/x.jpg?v=<hash> — long-cached but busts when the file changes."""
    f = ROOT / path.lstrip('/')
    h = hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else '0'
    return path + '?v=' + h

SITE  = "Felt Experience Poker"
TG    = "https://t.me/feltexperience"
YT    = "https://youtube.com/@feltexperiencepoker"
YT_ALL = "https://www.youtube.com/@feltexperiencepoker/videos"
APPLY = "https://apply.feltexperiencepoker.com"
REPLAY= "https://replayer.feltexperiencepoker.com"
# The hand in the homepage screenshot. Clicking the image opens it, rather
# than dropping a first-time visitor on an empty paste box.
HERO_HAND = REPLAY + "/?h=PZCxagQxDET_RfVgJNna2y3ThaQ6CGmMi5AN7MGRwN3_Q5AsFoEs3iB7PF3BYAi4mHcsEPQuoNefxx9BmEEv-_tOkIGuoM_b_f51-1WCiBYD0UCvJ6-EbSlqoOvxcbjWTq0RpNWyzh07ueU7TpeTLoR1Lc3xCEvsJsOEQIIxKnigM1qelqcTLReLFkRSUS9XZCoCja_5_dUrmeasqWvoG7ZkmnNNvXqMY4Cuz8uh3297fVJYnPHN8GYmbl2ha9ksVqSwjX8"
STRIPE= "https://buy.stripe.com/9B68wQ2I35lq2YIgFW5kk01"      # $149/mo coaching group
BUY2   = "https://buy.stripe.com/cNi00kbez9BGarablC5kk06"     # 2 sessions, $680
BUY5   = "https://buy.stripe.com/9B614ogyT4hm1UE89q5kk07"     # Silver, $1,600
BUY10  = "https://buy.stripe.com/7sYdRa6YjaFKczigFW5kk08"     # Gold, $3,000
MAIL  = "feltexperiencepoker@gmail.com"

NAV = [("index.html#videos","Videos"),("coaching.html","Coaching"),("staking.html","Staking"),
       ("clubs.html","Clubs"),("tools.html","Tools"),(REPLAY,"Replayer")]

def url_for(page):
    """coaching.html -> /coaching ; index.html -> / ; 404 keeps its filename."""
    if page.startswith('http'): return page
    if '#' in page:
        base, frag = page.split('#', 1)
        return url_for(base) + '#' + frag
    if page == 'index.html': return '/'
    if page == '404.html':   return '/404.html'
    return '/' + page[:-len('.html')]

def shell(page, title, desc, body):
    parts = []
    for h, t in NAV:
        cls = ' class="on"' if h == page else ''
        ext = ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        hide = ' class="hide-mobile"' if t == 'Replayer' and not cls else ''
        if hide and cls: hide = ''
        parts.append('<a href="' + url_for(h) + '"' + (cls or hide) + ext + '>' + t + '</a>')
    links = "".join(parts)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
{'<meta name="robots" content="noindex" />' if page == '404.html' else '<link rel="canonical" href="https://feltexperiencepoker.com' + url_for(page) + '" />'}
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:type" content="website" />
<link rel="icon" href="{asset("/assets/favicon.svg")}" type="image/svg+xml" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@400;500;600;700&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/styles.css" />
</head>
<body>
<nav><div class="wrap nav-in">
  <a class="mark" href="/"><b>FELT</b> EXPERIENCE</a>
  <div class="nav-links">{links}</div>
</div></nav>
{body}
<div class="wrap"><footer>
  <div class="foot-contact">
    <div class="colhead">Get in touch</div>
    <div class="foot-line">Telegram: <a href="{TG}" target="_blank" rel="noopener">@feltexperience</a></div>
    <div class="foot-line">Discord: feltexperience</div>
    <div class="foot-line">Email: <a href="mailto:{MAIL}">{MAIL}</a></div>
  </div>
  <div class="foot-meta">
    <div class="c"><a href="/refunds">Refunds &amp; scheduling</a></div>
    <div class="c">&copy; {SITE}</div>
  </div>
</footer></div>
</body>
</html>
"""

RULE = '<div class="rule"><span>&#9824;</span><i></i></div>'

# ---------------------------------------------------------------- from the channel
# Three hand-picked videos for the homepage. To change one, swap its id (the
# part after "v=" in the video's YouTube address) and title, then rebuild.
VIDEOS = [
    ("QcfDGW1-v1c", "The Bad Boy Corner"),
    ("CxMHNC5Qiz0", "Turn Probe Masterclass"),
    ("3KtJc9RL1Nw", "I Played Heads-Up Against My Student"),
]

def video_card(vid, title):
    t = html.escape(title)
    return (f'<a class="vid" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">'
            f'<div class="thumb"><img src="https://i.ytimg.com/vi/{vid}/maxresdefault.jpg" width="1280" height="720" '
            f'loading="lazy" alt="" /></div><div class="t">{t}</div></a>')

VIDEO_CARDS = "\n    ".join(video_card(v, t) for v, t in VIDEOS)

# ---------------------------------------------------------------- home
home = f"""
<div class="wrap hero">
  <h1>Solvers tell you what's correct.<br/><span class="g">Understanding why is how you make money.</span></h1>
  <p class="lede">I'm Dustin, the guy behind Felt Experience Poker. I've played online poker
     professionally since 2007, and these days I mostly play 2kNL. Every week I break down real hands
     on YouTube, including the ones I got wrong.</p>
  <div class="cta">
    <a class="btn p" href="{YT}" target="_blank" rel="noopener">Watch on YouTube</a>
    <a class="btn s" href="/coaching">Work with me</a>
  </div>
</div>

<div class="wrap videos">
  {RULE}
  <div class="eyebrow">Free strategy</div>
  <h2 id="videos">From the channel</h2>
  <div class="vids">
    {VIDEO_CARDS}
  </div>
  <div class="vids-after">
    <a class="btn s" href="{YT_ALL}" target="_blank" rel="noopener">View all on YouTube</a>
  </div>
</div>

<div class="band"><div class="wrap">
  {RULE.replace('margin','margin')}
  <div class="eyebrow">Free tool</div>
  <h2>Step through a hand right now</h2>
  <p class="sub">My hand replayer is free and needs no signup. Paste a hand history from PokerStars,
     GGPoker, ACR, Ignition, or ClubGG, or manually create your own, and walk through it street by street.</p>
  <a class="shot" href="{HERO_HAND}" target="_blank" rel="noopener">
    <img src="{asset("/assets/replayer-1200.jpg")}"
         srcset="{asset("/assets/replayer-1200.jpg")} 1200w, {asset("/assets/replayer-2400.jpg")} 2400w"
         sizes="(max-width: 900px) 92vw, 1120px"
         width="1200" height="674"
         alt="The Felt Experience hand replayer showing a turn bet labeled b75, or 75% of the pot" />
  </a>
  <div class="after">
    <span>Shared links show a picture of the hand, so you can post spots anywhere.</span>
    <a class="btn s" href="{REPLAY}" target="_blank" rel="noopener">Open the replayer &rarr;</a>
  </div>
</div></div>

<div class="wrap pitch">
  <div class="grp-home">
    <div class="intro">
      <div class="who">Work with me</div>
      <h2>Private coaching group</h2>
      <p>Bring the hands you're still thinking about the next morning. We'll work through them
         together in Discord and on our monthly live call.</p>
    </div>
    <div class="act">
      <div class="join">
        <a class="btn p" href="{STRIPE}" target="_blank" rel="noopener">Join the group</a>
        <div class="cost"><b>$149</b> / month<span>Cancel anytime</span></div>
      </div>
      <a class="alt" href="/coaching#one-on-one">Looking for 1-on-1 coaching?</a>
    </div>
    <ul class="ticks">
      <li>Ongoing hand discussions with me and the group</li>
      <li>Monthly live coaching and all past recordings</li>
      <li>A personal database review when you join</li>
    </ul>
  </div>
</div>

<div class="wrap">
  {RULE}
  <div class="eyebrow">What viewers say</div>
  <div class="quotes">
    <blockquote class="qcard">
      <p>This is probably the best solver/study based video I've ever watched, and I've been
         watching training videos since the CTS/Stinger days.</p>
      <p>Very dense material, but extremely valuable and well explained.</p>
      <cite>@younggunz20</cite>
    </blockquote>
    <blockquote class="qcard">
      <p>Great video! These are by far the best poker contents out there, so I have to thank you
         so much for doing them!</p>
      <cite>@hefestisllove6056</cite>
    </blockquote>
    <blockquote class="qcard">
      <p>Very underrated channel with great content. Looking forward to the next one</p>
      <cite>@sauceboss4895</cite>
    </blockquote>
    <blockquote class="qcard">
      <p>Your stuff just keeps getting better, easily my favourite channel atm</p>
      <cite>@pokerinfobot</cite>
    </blockquote>
    <blockquote class="qcard">
      <p>Perhaps the best poker content there is available for free.</p>
      <cite>@sachaalter851</cite>
    </blockquote>
  </div>
  <div class="attrib">From the comments on the <a href="{YT}" target="_blank" rel="noopener">Felt Experience Poker</a> channel</div>
</div>
"""

# ---------------------------------------------------------------- coaching
coaching = f"""
<div class="wrap hero" style="padding-bottom:40px">
  <div class="eyebrow">Coaching</div>
  <h1 style="margin-top:14px">Two ways to work with me</h1>
  <p class="lede">Both are built on the same thing: solver-informed heuristics crossed with what the
     player pool actually does. Pick whichever fits the level of individual attention you're
     looking for.</p>
  <p class="cred">Pro since 2007 &middot; Mostly plays 2kNL &middot; Former PokerStrategy and Red Chip Poker coach</p>
</div>

<div class="wrap fork">
  <div class="path hi">
    <div class="who">Best value</div>
    <h2>Coaching Group</h2>
    <div class="price">$149 / month &middot; cancel anytime</div>
    <p>Monthly live group coaching calls, an active Discord server to discuss hands with me and
       other winning players, and access to every group coaching recording.</p>
    <a class="btn p" href="{STRIPE}" target="_blank" rel="noopener">Join the group</a>
  </div>
  <div class="path">
    <div class="who">Most direct</div>
    <h2>1-on-1 Coaching</h2>
    <div class="price">$300 to $340 per session</div>
    <p>Your database, your hands, your leaks. For serious 100NL&ndash;2kNL players who want the spots
       costing them money found and fixed rather than explained in general.</p>
    <a class="btn s" href="#one-on-one">See 1-on-1 details</a>
  </div>
</div>

<div class="wrap">
  {RULE}
  <h2>The Coaching Group</h2>
  <p class="sub">A private group for players who want to move up in stakes, with ongoing coaching
     alongside other winning players.</p>
  <div class="grp">
    <div>
      <div class="colhead">Includes</div>
      <ul class="ticks">
        <li>Monthly live group coaching</li>
        <li>Private Discord study group</li>
        <li>Access to all past group coaching recordings</li>
        <li>One personalized database review when you join</li>
        <li>Access to custom HUDs and pop-ups</li>
      </ul>
    </div>
    <div>
      <div class="p">$149<small> / month</small></div>
      <div class="fine">Cancel anytime. Once you sign up you'll be emailed an invite link within
        one business day.</div>
      <a class="btn s" style="margin-top:20px" href="{STRIPE}" target="_blank" rel="noopener">Join the group</a>
    </div>
  </div>

  {RULE}
  <h2 id="one-on-one">1-on-1 Coaching</h2>
  <p class="sub">Sessions are built around your game. We often start by diving into your database
     to find your biggest leaks. The plan is different for each player.</p>

  <div class="cols">
    <div>
      <div class="colhead">What sessions can cover</div>
      <ul class="ticks">
        <li>Database and leak analysis</li>
        <li>Hand-history review</li>
        <li>Solver study and interpretation</li>
        <li>Strategic heuristics and study planning</li>
        <li>Population tendencies and exploits</li>
      </ul>
    </div>
  </div>

  <div class="pkg-note">Every session is <b>75 minutes</b></div>
  <div class="cards">
    <div class="card">
      <div class="tier">2 Sessions</div><div class="count">Minimum booking</div>
      <div class="money"><div class="price2">$680</div><div class="per">$340 per session</div></div>
      <a class="btn s" href="{BUY2}" target="_blank" rel="noopener">Book 2 Sessions</a>
    </div>
    <div class="card s">
      <div class="tier">Silver Package</div><div class="count">5 sessions</div>
      <div class="money"><div class="price2">$1,600</div><div class="per">$320 per session</div></div>
      <a class="btn s" href="{BUY5}" target="_blank" rel="noopener">Book Silver Package</a>
    </div>
    <div class="card g">
      <div class="tier">Gold Package</div><div class="count">10 sessions</div>
      <div class="money"><div class="price2">$3,000</div><div class="per">$300 per session</div>
        <div class="extra">Includes 6 months in my private Discord group with monthly live calls and
          ongoing hand discussions</div></div>
      <a class="btn s" href="{BUY10}" target="_blank" rel="noopener">Book Gold Package</a>
    </div>
  </div>
  <div class="mid-note">Questions before you book? <a href="{TG}" target="_blank" rel="noopener">Message me on Telegram</a>.</div>

  <div class="about">
    <div class="about-photo"><img src="/assets/dustin.jpg" width="150" height="150"
      loading="lazy" alt="Dustin Goldklang" /></div>
    <div><div class="colhead">About me</div><p>My name is Dustin. I've played online poker professionally since 2007, and these
      days I mostly play 2kNL. I was a video coach for PokerStrategy and Red Chip Poker, and I run the
      Felt Experience Poker YouTube channel, where I break down real hands and the theory behind
      them every week.</p></div>
  </div>
</div>
"""

# ---------------------------------------------------------------- staking
staking = f"""
<div class="wrap hero" style="padding-bottom:34px">
  <div class="eyebrow">Apply</div>
  <h1 style="margin-top:14px">Staking and coaching for profits</h1>
  <p class="lede">One application covers both programs: staking, where you play on my roll, or coaching
     for profits, where I coach you in exchange for a share of what you win while you keep playing on
     your own roll.</p>
  <p class="sub">Terms depend on stakes and volume; you will be sent a personalized offer if accepted.</p>
</div>

<div class="wrap">
  <div class="rule tight"><span>&#9824;</span><i></i></div>
  <div class="colhead">What I look for</div>
  <ul class="ticks">
    <li><b>A solid baseline</b> &ndash; you have a basic understanding of the game and your preflop frequencies are in
        reasonable shape.</li>
    <li><b>Consistency</b> &ndash; you keep a regular playing and studying schedule.</li>
    <li><b>A growth mindset</b> &ndash; poker is complex, and reaching the top levels takes a commitment
        to keep improving.</li>
  </ul>
  <div class="mid" style="justify-content:flex-start;margin-top:30px">
    <a class="btn p" href="{APPLY}" target="_blank" rel="noopener">Apply for staking or CFP &rarr;</a>
  </div>
</div>
"""

# ---------------------------------------------------------------- clubs
clubs = f"""
<div class="wrap hero" style="padding-bottom:34px">
  <div class="eyebrow">Play</div>
  <h1 style="margin-top:14px">Club access</h1>
  <p class="lede">I offer access to selected ClubGG and PokerBros clubs for players and agents.
     Message me on Telegram <a href="{TG}" target="_blank" rel="noopener">@feltexperience</a> for club
     information and rakeback arrangements.</p>
  <div class="cta">
    <a class="btn p" href="{TG}" target="_blank" rel="noopener">Request club info</a>
  </div>
</div>

<div class="wrap">
  <div class="rule tight"><span>&#9824;</span><i></i></div>
  <div class="colhead">What I can help with</div>
  <ul class="ticks">
    <li><b>Finding the right games</b> &ndash; clubs with active games at your stakes, during the hours
        you play.</li>
    <li><b>Rakeback deals</b> &ndash; arrangements for both players and agents.</li>
    <li><b>Getting set up</b> &ndash; downloading the app, joining, and anything else you need to start
        playing.</li>
  </ul>
  <div class="cta" style="margin-top:30px">
    <a class="btn s" href="/staking">Looking for a stake instead?</a>
  </div>
</div>
"""

# ---------------------------------------------------------------- tools
def tool(name, url, desc, perk=""):
    p = f' <span class="perk">{perk}</span>' if perk else ""
    return (f'<div class="tool"><div class="n">{name}</div>'
            f'<div class="d">{desc}{p}</div>'
            f'<a class="go" href="{url}" target="_blank" rel="noopener">Visit &rarr;</a></div>')

tools = f"""
<div class="wrap hero" style="padding-bottom:26px">
  <div class="eyebrow">Tools</div>
  <h1 style="margin-top:14px">What I actually use</h1>
  <p class="lede">These are the tools I use to make studying, tracking, and decision-making more
     efficient. Some links give you a discount and pay me a commission.</p>
</div>
<div class="wrap">
  {tool("Felt Experience Replayer", REPLAY, "My free poker hand replayer. No signup, works with hand histories from every major site.", "Free")}
  {tool("GTO Wizard", "https://gtowizard.com/p/feltexperience/", "Top-tier study tool with high-speed custom solving.", "10% off through this link")}
  {tool("Hand2Note", "https://hand2note.com?rid=71022", "Tracking, database, analysis, and HUD software.", "Code FELT for 10% off")}
  {tool("Intuitive Tables", "https://transactions.sendowl.com/stores/13446/331249", "Multi-tabling software with custom hotkeys, layouts, overlays, RNG, and timing tell data.", "Two week free trial")}
</div>
"""


# ---------------------------------------------------------------- 404
notfound = f"""
<div class="wrap hero" style="padding-bottom:40px">
  <div class="eyebrow">404</div>
  <h1 style="margin-top:14px">That page doesn't exist</h1>
  <p class="lede">The link may be out of date, or I may have moved something. Everything on the site
     is one click away in the menu above.</p>
  <div class="cta">
    <a class="btn p" href="/">Back to the homepage</a>
    <a class="btn s" href="{REPLAY}" target="_blank" rel="noopener">Open the replayer</a>
  </div>
</div>
"""

# ---------------------------------------------------------------- refunds
refunds = f"""
<div class="wrap hero" style="padding-bottom:40px">
  <div class="eyebrow">Policies</div>
  <h1 style="margin-top:14px">Refunds and scheduling</h1>
  <p class="lede">The short version: if I haven't delivered it yet, you can have your money back.</p>
</div>

<div class="wrap">
  {RULE}
  <h2>1-on-1 coaching packages</h2>
  <p class="sub">Unused sessions are refundable within 60 days of purchase. Completed sessions are
     charged at the single-session rate of $340, and the balance is returned.</p>
  <p class="sub">For example: if you buy the Gold Package and decide after three sessions that it
     isn't working for you, those three are charged at $340 each and the remaining $1,980
     is refunded.</p>
  <p class="sub">Sessions are valid for 12 months from the date of purchase.</p>

  {RULE}
  <h2>The Coaching Group</h2>
  <p class="sub">$149 per month, cancel anytime. Canceling stops the next payment, and you keep
     access for the rest of the month you have already paid for. Partial months aren't refunded.</p>

  {RULE}
  <h2>Scheduling</h2>
  <p class="sub">I'll email you within one business day of your purchase with a link to schedule
     your sessions at your convenience.</p>
  <p class="sub">Reschedule any time with at least 24 hours' notice. A session that's missed, or
     canceled with less than 24 hours' notice, counts as completed.</p>

  {RULE}
  <h2>Questions</h2>
  <p class="sub">Email me at <a href="mailto:{MAIL}">{MAIL}</a> or message me on Telegram at
     <a href="{TG}" target="_blank" rel="noopener">@feltexperience</a>, and I'll get back to you
     within one business day.</p>
</div>
"""


PAGES = [
  ("index.html",   f"{SITE} – No-Limit Hold'em Cash Game Strategy",
   "Free weekly no-limit hold'em strategy, a free hand replayer, coaching, staking, and club access.", home),
  ("coaching.html", f"Poker Coaching – {SITE}",
   "One-on-one NLHE cash coaching for 100NL-2kNL players, and a $149/month coaching group.", coaching),
  ("staking.html", f"Staking & Coaching for Profits – {SITE}",
   "Apply for staking or coaching for profits with Felt Experience Poker.", staking),
  ("clubs.html",   f"Club Access – {SITE}",
   "Access to selected ClubGG and PokerBros clubs for players and agents, with rakeback.", clubs),
  ("tools.html",   f"Poker Tools I Use – {SITE}",
   "The study, tracking, and multi-tabling tools I use, including my free hand replayer.", tools),
  ("refunds.html", f"Refunds and Scheduling – {SITE}",
   "Refund and scheduling policy for Felt Experience Poker coaching and the coaching group.", refunds),
  ("404.html",     f"Page not found – {SITE}",
   "That page doesn't exist.", notfound),
]

# study/ is hand-maintained, not generated here: those pages are standalone
# apps with their own styling, sitting behind the netlify.toml password gate.
for page, title, desc, body in PAGES:
    (ROOT / page).write_text(shell(page, title, desc, body))
    print("wrote", page)
