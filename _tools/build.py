# -*- coding: utf-8 -*-
"""Emits plain static HTML for isr2026.github.io. Output needs no build step."""
import os, io

# Repo root: this script lives in _tools/, so write one level up.
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE_URL   = "https://isr2026.github.io/"
CONF_TITLE = "IEEE ISR/SIAS 2026"
CONF_FULL  = ("2026 IEEE International Conference on Intelligence and Safety for Robotics / "
              "Safety of Industrial Automated Systems")
CONF_DATES = "December 2–4, 2026"
CONF_VENUE = "INTEX Osaka, Osaka, Japan"
CFP_PDF    = "assets/docs/ISRSIAS2026_cfp_2st.pdf"
# Generic IEEE RAS PaperPlaza entry page. Replace with the conference-specific
# URL when the Program Chair supplies it (see the note on the submission page).
SUBMIT_URL = "https://ras.papercept.net/conferences/scripts/start.pl"
REGISTRATION_URL = "https://amarys-jtb.jp/isr2026/"
# The committee's own program on PaperPlaza, first seen 2026-11-11 and marked
# "last updated on November 8, 2026 ... tentative and subject to change". The
# program at a glance below mirrors it; each session links to the day page,
# which carries the papers, authors and abstracts.
PP = "https://ras.papercept.net/conferences/scripts/rtf/"
CONTACT_EMAIL = "M-isrsias2026-info-ml@aist.go.jp"

NAV = [
    ("index.html",        "Home"),
    ("about.html",        "About"),
    ("dates.html",        "Important Dates"),
    ("registration.html", "Registration"),
    ("submission.html",   "Submission"),
    ("poster.html",       "Poster"),
    ("program.html",      "Program"),
    ("plenary.html",      "Plenary Talks"),
    ("presentation.html", "Presentation"),
    ("venue.html",        "Venue"),
    ("accommodation.html","Accommodation"),
    ("committee.html",    "Committee"),
    ("contact.html",      "Contact"),
]

# Header navigation. A third element groups pages under a dropdown; the first
# child is the parent section's own page. NAV above stays flat and drives the
# footer, so every page is still one click away if the dropdowns never open.
HEADER_NAV = [
    ("index.html",        "Home",             None),
    (None,                "About",            [("about.html",        "About the Conference"),
                                               ("committee.html",    "Committee")]),
    ("dates.html",        "Important Dates",  None),
    ("registration.html", "Registration",     None),
    (None,                "Submission",       [("submission.html",   "Paper Submission"),
                                               ("poster.html",       "Poster Presentation")]),
    (None,                "Program",          [("program.html",      "Program at a Glance"),
                                               ("plenary.html",      "Plenary Talks"),
                                               ("presentation.html", "Presentation Guidelines")]),
    (None,                "Venue",            [("venue.html",        "Venue & Access"),
                                               ("accommodation.html","Accommodation")]),
    ("contact.html",      "Contact",          None),
]

def _nav(page):
    out = []
    for href, label, children in HEADER_NAV:
        if not children:
            cur = ' aria-current="page"' if href == page else ''
            out.append('        <a href="%s"%s>%s</a>' % (href, cur, label))
            continue
        gid = "navmenu-" + label.lower().replace(" ", "-")
        active = ' is-active' if any(h == page for h, _ in children) else ''
        out.append('        <div class="nav-group">')
        out.append('          <button type="button" class="nav-toggle%s" aria-expanded="false" aria-controls="%s">%s<span class="nav-caret" aria-hidden="true"></span></button>'
                   % (active, gid, label))
        out.append('          <div class="nav-menu" id="%s">' % gid)
        for h, l in children:
            cur = ' aria-current="page"' if h == page else ''
            out.append('            <a href="%s"%s>%s</a>' % (h, cur, l))
        out.append('          </div>')
        out.append('        </div>')
    return "\n".join(out)

# Site-wide strip above the header pointing to the poster call. It hides
# itself once PaperPlaza closes. Extended four times by the Program Chair: to
# October 30 on 2026-10-25, to November 6 on 2026-11-05, to November 13 on
# 2026-11-06, and to November 20 on 2026-11-19, which the Program Chair set in
# PaperPlaza first and then asked us to publish. DST has ended, so 23:59:59
# Pacific is PST and November 20 lands at 2026-11-21 07:59:59 UTC. The banner
# had already hidden itself on 2026-11-14 under the old date and comes back
# with this change. Not shown on the poster page itself.
#
# RETIRED 2026-11-25. The call closed on November 20 and the banner had already
# hidden itself in the browser; it is now switched off at the source so the
# markup is not emitted on twelve pages at all. Everything below is kept intact
# so the strip can be brought back by deleting the early return - set
# POSTER_CLOSES_UTC and the date in the text first.
POSTER_CLOSES_UTC = "2026-11-21T08:00:00Z"
POSTER_BANNER_RETIRED = True

def poster_banner(page):
    if POSTER_BANNER_RETIRED or page == "poster.html":
        return ""
    return """
  <div class="site-banner" id="poster-banner">
    <div class="site-banner-inner">
      <span><strong>Call for Posters</strong> &mdash; abstracts are open until <strong>November 20, 2026</strong></span>
      <a class="site-banner-link" href="poster.html">Submit a Poster &rarr;</a>
    </div>
  </div>
  <script>
    if (Date.now() > Date.parse('%s')) document.getElementById('poster-banner').hidden = true;
  </script>
""" % POSTER_CLOSES_UTC

def head(page, title, desc):
    nav = _nav(page)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | {CONF_TITLE}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{SITE_URL}{'' if page == 'index.html' else page}" />

  <!-- Social sharing -->
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{CONF_TITLE}" />
  <meta property="og:title" content="{title} | {CONF_TITLE}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{SITE_URL}{'' if page == 'index.html' else page}" />
  <meta property="og:image" content="{SITE_URL}assets/img/Osaka.png" />
  <meta name="twitter:card" content="summary_large_image" />

  <link rel="stylesheet" href="assets/css/style.css" />
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
{poster_banner(page)}
  <header class="site-header">
    <div class="header-inner">
      <a class="site-logo" href="index.html" aria-label="{CONF_TITLE} home">
        <span class="logo-mark" aria-hidden="true">ISR<br />SIAS</span>
        <span>{CONF_TITLE}</span>
      </a>

      <nav class="site-nav" aria-label="Main navigation">
{nav}
      </nav>
    </div>
  </header>
"""

def foot():
    links = "\n".join('        <li><a href="%s">%s</a></li>' % (h, l) for h, l in NAV)
    return f"""
  <footer class="site-footer">
    <div class="footer-inner">
      <ul class="footer-nav">
{links}
      </ul>

      <p>
        <strong>{CONF_TITLE}</strong><br />
        {CONF_DATES} &nbsp;&middot;&nbsp; {CONF_VENUE}
      </p>

      <div class="footer-logos">
        <a href="https://www.ieee.org/" target="_blank" rel="noopener noreferrer">
          <img class="logo-white" src="https://upload.wikimedia.org/wikipedia/commons/2/21/IEEE_logo.svg"
               alt="IEEE" width="110" height="38" />
        </a>
        <a href="https://www.neca.or.jp/" target="_blank" rel="noopener noreferrer">
          <img class="logo-white" src="assets/img/NECA_LOGO.png" alt="NECA" width="110" height="38" />
        </a>
      </div>

      <p>
        &copy; 2026 {CONF_TITLE}.
      </p>
    </div>
  </footer>

  <script>
    // Header dropdowns. Without this the menus still open on hover and on
    // keyboard focus (CSS), and every page is reachable from the footer.
    (function () {{
      var groups = [].slice.call(document.querySelectorAll('.nav-group'));
      if (!groups.length) return;

      function close(g) {{
        g.removeAttribute('data-open');
        var b = g.querySelector('.nav-toggle');
        if (b) b.setAttribute('aria-expanded', 'false');
      }}
      function closeAll(except) {{
        groups.forEach(function (g) {{ if (g !== except) close(g); }});
      }}

      groups.forEach(function (g) {{
        var btn = g.querySelector('.nav-toggle');
        if (!btn) return;
        btn.addEventListener('click', function () {{
          var open = g.getAttribute('data-open') === 'true';
          closeAll(g);
          if (open) {{
            close(g);
          }} else {{
            g.setAttribute('data-open', 'true');
            btn.setAttribute('aria-expanded', 'true');
          }}
        }});
        g.addEventListener('keydown', function (e) {{
          if (e.key === 'Escape' && g.getAttribute('data-open') === 'true') {{
            close(g);
            btn.focus();
          }}
        }});
      }});

      document.addEventListener('click', function (e) {{
        if (!e.target.closest('.nav-group')) closeAll(null);
      }});
    }})();

    // Smooth scrolling for in-page links. It cannot simply be set in CSS: with
    // it on, the browser animates the jump to a #fragment while the page is
    // still loading, abandons the animation, and leaves the visitor at the top
    // of the page - so a link, a bookmark or a shared URL ending in #something
    // silently fails. So: land on the fragment first, with scrolling still
    // instant, and only then turn smooth on for the links the visitor clicks.
    // Without this block the anchors still work, they just jump.
    (function () {{
      function on() {{
        var id = location.hash.length > 1 && decodeURIComponent(location.hash.slice(1));
        var el = id && document.getElementById(id);
        if (el) el.scrollIntoView();
        document.documentElement.classList.add('scroll-smooth');
      }}
      if (document.readyState === 'complete') on();
      else window.addEventListener('load', on);
    }})();
  </script>
</body>
</html>
"""

def hero(kicker, h1, lead, extra=""):
    return f"""
  <section class="hero compact">
    <div class="hero-inner">
      <div class="eyebrow">{kicker}</div>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      {extra}
    </div>
  </section>
"""

def tba(what, note=""):
    return f"""      <div class="tba">
        <h3>To be announced</h3>
        <p>{what}{(' ' + note) if note else ''}</p>
      </div>
"""

def write(page, title, desc, body):
    with io.open(os.path.join(OUT, page), "w", encoding="utf-8") as f:
        f.write(head(page, title, desc) + body + foot())
    print("wrote", page)

# ---------------------------------------------------------------- Home

write("index.html", "Home",
      f"{CONF_FULL}. {CONF_DATES}, {CONF_VENUE}.",
f"""
  <section class="hero">
    <div class="hero-inner split">
      <div>
        <div class="eyebrow">{CONF_DATES} &middot; Osaka, Japan</div>
        <h1>{CONF_TITLE}</h1>
        <p class="lead">
          {CONF_FULL}
        </p>
        <p class="lead"><em>Where robotics meets intelligence, safety, and wellbeing.</em></p>

        <div class="hero-meta">
          <span class="meta-pill">{CONF_DATES}</span>
          <span class="meta-pill">{CONF_VENUE}</span>
          <span class="meta-pill">IEEE Conference</span>
        </div>

        <div class="hero-actions">
          <a class="btn btn-outline" href="submission.html">Submission Information</a>
          <a class="btn btn-outline" href="{CFP_PDF}" target="_blank" rel="noopener noreferrer">
            Call for Papers (PDF)
          </a>
        </div>
      </div>

      <aside class="hero-card poster-cta" aria-labelledby="poster-cta-title">
        <img class="poster-cta-photo" src="assets/img/poster-session-1.jpg" width="1400" height="1050"
             alt="Attendees discussing posters with presenters at a poster session" />
        <div class="poster-cta-body">
          <div class="status-label is-open">&#9679; Program published</div>
          <h2 id="poster-cta-title">Conference Program</h2>
          <p class="poster-cta-deadline">December 2&ndash;4, 2026 &middot; INTEX Osaka</p>
          <p>Oral sessions in two rooms, two poster sessions and two plenary talks. Paper titles, authors and abstracts are online.</p>
          <a class="btn btn-accent btn-lg btn-block" href="program.html">Program at a Glance &rarr;</a>
          <p class="poster-cta-next">
            Presenting? See the <a href="presentation.html">presentation guidelines</a> &middot;
            <a href="dates.html">All dates</a>
          </p>
        </div>
      </aside>
    </div>
  </section>

  <main id="main">

    <section class="section" aria-labelledby="announcements">
      <div class="section-heading">
        <span class="kicker">Latest</span>
        <h2 id="announcements">Announcements</h2>
      </div>

      <div class="card">
        <ul class="announcement-list">
          <li class="announcement-item" data-date="2026-11-25">
            <span class="announcement-date">November 25, 2026</span>
            <a href="registration.html">
              Poster submission and online registration are closed; on-site registration opens December 2
            </a>
          </li>

          <li class="announcement-item" data-date="2026-11-19">
            <span class="announcement-date">November 19, 2026</span>
            <a href="poster.html">
              Poster submission deadline extended to November 20, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-11-17">
            <span class="announcement-date">November 17, 2026</span>
            <a href="registration.html">
              Early-bird rate extended to November 20, 2026; the Regular rate is withdrawn
            </a>
          </li>

          <li class="announcement-item" data-date="2026-11-06">
            <span class="announcement-date">November 6, 2026</span>
            <a href="poster.html">
              Poster submission deadline extended to November 13, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-11-06">
            <span class="announcement-date">November 6, 2026</span>
            <a href="registration.html">
              Early-bird registration extended to November 13, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-11-05">
            <span class="announcement-date">November 5, 2026</span>
            <a href="poster.html">
              Poster submission deadline extended again
            </a>
          </li>

          <li class="announcement-item" data-date="2026-10-30">
            <span class="announcement-date">October 30, 2026</span>
            <a href="registration.html">
              Registration is now open &mdash; the JTB registration site is live
            </a>
          </li>

          <li class="announcement-item" data-date="2026-10-25">
            <span class="announcement-date">October 25, 2026</span>
            <a href="program.html">
              Program at a glance published &mdash; session schedule and rooms for all three days
            </a>
          </li>

          <li class="announcement-item" data-date="2026-10-25">
            <span class="announcement-date">October 25, 2026</span>
            <a href="poster.html">
              Poster submission deadline extended to October 30, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-10-20">
            <span class="announcement-date">October 20, 2026</span>
            <a href="submission.html">
              Notifications of paper acceptance have been sent &mdash; camera-ready final papers are due November 2, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-10-03">
            <span class="announcement-date">October 3, 2026</span>
            <a href="poster.html">
              Poster presentations &mdash; abstract submission is open until October 25, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-09-05">
            <span class="announcement-date">September 5, 2026</span>
            <a href="submission.html">
              Paper submission is now closed &mdash; notification of acceptance by October 18, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-09-01">
            <span class="announcement-date">September 1, 2026</span>
            <a href="dates.html">
              Paper submission deadline extended to September 5, 2026
            </a>
          </li>

          <li class="announcement-item" data-date="2026-08-06">
            <span class="announcement-date">August 6, 2026</span>
            <a href="submission.html">
              Paper submission is now open &mdash; submit via IEEE RAS PaperPlaza
            </a>
          </li>

          <li class="announcement-item" data-date="2026-07-31">
            <span class="announcement-date">July 31, 2026</span>
            <a href="dates.html">
              Important dates updated &mdash; paper submission deadline extended to August 28, 2026
            </a>
          </li>

          <li class="announcement-item">
            <span class="announcement-date">July 31, 2026</span>
            <a href="{CFP_PDF}" target="_blank" rel="noopener noreferrer">
              <span class="badge badge-pdf">PDF</span>
              Download the Call for Papers
            </a>
          </li>
        </ul>
      </div>

      <script>
        // Show the NEW badge only on announcements from the last 30 days.
        (function () {{
          var MAX_DAYS = 30;
          var today = new Date();
          document.querySelectorAll('.announcement-item[data-date]').forEach(function (item) {{
            var posted = new Date(item.getAttribute('data-date') + 'T00:00:00');
            var ageDays = (today - posted) / 86400000;
            if (ageDays < 0 || ageDays > MAX_DAYS) return;
            var link = item.querySelector('a');
            if (!link || link.querySelector('.badge-new')) return;
            var badge = document.createElement('span');
            badge.className = 'badge badge-new';
            badge.textContent = 'NEW';
            link.insertBefore(badge, link.firstChild);
          }});
        }})();
      </script>
    </section>

    <section class="section" aria-label="Conference imagery">
      <div class="image-strip">
        <img src="assets/img/ConceptImage1.png" alt="Robot and human collaboration concept" loading="lazy" />
        <img src="assets/img/Intex_Osaka.png" alt="INTEX Osaka convention centre" loading="lazy" />
        <img src="assets/img/ConceptImage2.png" alt="Industrial automation concept" loading="lazy" />
      </div>
    </section>

    <section class="section" aria-labelledby="about-short">
      <div class="section-heading">
        <span class="kicker">About</span>
        <h2 id="about-short">Intelligence, Safety, and Wellbeing</h2>
      </div>

      <div class="prose">
        <p>
          Humans and robot systems coexist with each other in various domains. Robots assist humans in
          both public and private spaces for transportation and servant purposes, where the environments
          including humans need to be recognised for autonomous and safe operations. Workers perform
          collaborative operations with industrial robots in factories, where autonomy is a major concern
          for manpower saving under workers' safety.
        </p>
        <p>
          {CONF_TITLE} brings together an international community of experts to discuss a way forward in
          robot systems for the future of safety and security with intelligence.
          <a href="about.html">Read more about the conference</a>.
        </p>
      </div>
    </section>

    <section class="section" aria-labelledby="key-dates">
      <div class="section-heading">
        <span class="kicker">Important Dates</span>
        <h2 id="key-dates">Key Deadlines</h2>
      </div>

      <div class="grid-4">
        <article class="card date-card">
          <div class="label">Paper Submission</div>
          <div class="date">September 5, 2026</div>
        </article>
        <article class="card date-card">
          <div class="label">Notification</div>
          <div class="date">October 20, 2026</div>
        </article>
        <article class="card date-card highlight">
          <div class="label">Camera-ready</div>
          <div class="date">November 2, 2026</div>
        </article>
        <article class="card date-card">
          <div class="label">Conference</div>
          <div class="date">Dec 2&ndash;4, 2026</div>
        </article>
      </div>
    </section>

    <section class="footer-cta">
      <div>
        <h2>See you in Osaka</h2>
        <p>Every submission and registration deadline has passed. On-site registration opens at 08:30 on December 2.</p>
      </div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="program.html">Conference Program</a>
        <a class="btn btn-outline" href="presentation.html">Presentation Guidelines</a>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- About

write("about.html", "About",
      f"About {CONF_TITLE}: scope, aims, and topics of interest.",
hero("About", "About the Conference",
     "An international forum on intelligence and safety for robotics and industrial automated systems.") +
f"""
  <main id="main">

    <section class="section">
      <div class="prose">
        <p>
          Humans and robot systems coexist with each other in various domains. Robots assist humans in both
          public and private spaces for transportation and servant purposes, where the environments including
          humans need to be recognised again for autonomous and safe operations. Workers perform collaborative
          operations with industrial robots in factories, where autonomy is a major concern for manpower saving
          under workers' safety. These examples show that intelligence and safety are indispensable for
          human&ndash;robot coexistence, and that they need to be elaborately integrated.
        </p>
        <p>
          The concept of safety has evolved from the goal of eliminating accidents &mdash; reducing negatives to
          zero &mdash; to a new approach focused on contributing to human health, productivity in the workplace,
          and job satisfaction through safety. In other words, research and development of technologies that
          connect safety to well-being, along with their effective application, are now paramount.
        </p>
        <p>
          {CONF_TITLE} brings together an international community of experts to discuss a way forward in robot
          systems for the future of safety and security with intelligence, by provisions of new research results
          and perspectives of future developments as well as achievements of social implementation.
        </p>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Scope</span>
        <h2>Topics of Interest</h2>
        <p>Topics of interest include, but are not limited to, the following areas.</p>
      </div>

      <div class="grid-2">
        <article class="card topic-card">
          <h3>System Integration for Safety and Health</h3>
          <ul>
            <li>Control technologies</li>
            <li>Robotics</li>
            <li>Network systems</li>
            <li>Integration platform</li>
            <li>Software design, hardware design</li>
            <li>Active and passive safety systems</li>
          </ul>
        </article>

        <article class="card topic-card">
          <h3>Artifacts</h3>
          <ul>
            <li>Mechatronics systems</li>
            <li>Automation</li>
            <li>Virtual reality</li>
            <li>Entertainment systems</li>
          </ul>
        </article>

        <article class="card topic-card">
          <h3>Health and Safety, Human Centered, Human in the Loop</h3>
          <ul>
            <li>Welfare systems</li>
            <li>Human factors</li>
            <li>Environment / ecological systems</li>
            <li>Bio systems</li>
            <li>Intelligent transportation systems</li>
          </ul>
        </article>

        <article class="card topic-card">
          <h3>Assistive Technologies</h3>
          <ul>
            <li>Large-scale system simulation</li>
            <li>Software systems</li>
            <li>Networking systems</li>
            <li>Decision making systems</li>
            <li>Recognition</li>
            <li>Human&ndash;robot interaction / collaboration</li>
          </ul>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Contribute</span>
        <h2>Workshops, Tutorials, and Special Sessions</h2>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3>Workshops and Tutorials</h3>
          <p>
            Proposals for half-day or full-day workshops or tutorials should include the title, organisers,
            an abstract, a brief description of the area of interest, and a list of prospective speakers.
          </p>
          <p><strong>Proposal deadline:</strong> July 1, 2026 (closed)</p>
        </article>

        <article class="card">
          <h3>Special Sessions</h3>
          <p>
            Special sessions provide the opportunity to focus in detail on particular emerging topics which are
            not reflected in the list of conference tracks, or which represent a specific working field where
            researchers would like to meet and discuss advances.
          </p>
          <p><strong>Proposal deadline:</strong> July 1, 2026 (closed)</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Reference</span>
        <h2>Call for Papers</h2>
      </div>
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>The CFP PDF is the official reference document.</strong>
          <p>
            <a href="{CFP_PDF}" target="_blank" rel="noopener noreferrer">Download the Call for Papers (PDF)</a>
          </p>
        </div>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Dates

write("dates.html", "Important Dates",
      f"Deadlines and key dates for {CONF_TITLE}.",
hero("Important Dates", "Important Dates",
     "Submission deadlines close at 23:59:59 Pacific Time, as enforced by PaperPlaza.") +
f"""
  <main id="main">

    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Paper submission closed on September 5, 2026.</strong>
          <p>
            Notifications of acceptance were sent on <strong>October 20, 2026</strong>,
            camera-ready final papers were due <strong>November 2, 2026</strong>, and
            <a href="poster.html">poster abstracts</a> closed on
            <strong>November 20, 2026</strong>. Every submission deadline has now passed;
            the next milestone is the conference itself. The
            <a href="{CFP_PDF}" target="_blank" rel="noopener noreferrer">CFP PDF</a>
            is the official reference document.
          </p>
        </div>
      </div>

      <div class="table-wrap">
        <table class="date-table">
          <caption>Schedule for IEEE ISR/SIAS 2026</caption>
          <thead>
            <tr>
              <th scope="col">Date</th>
              <th scope="col">Milestone</th>
              <th scope="col">Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>July 1, 2026</td>
              <td>Deadline for proposals for Special Sessions</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td>July 1, 2026</td>
              <td>Deadline for proposals for Workshops / Tutorials</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td>September 5, 2026</td>
              <td>Deadline for paper submission (2&ndash;4 page extended abstract)</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td>October 20, 2026</td>
              <td>Notification of paper acceptance</td>
              <td>Sent</td>
            </tr>
            <tr>
              <td><span class="date-old">October 30, 2026</span><br /><span class="date-old">November 6, 2026</span><br /><span class="date-old">November 13, 2026</span><br /><span class="date-new">November 20, 2026</span></td>
              <td>Deadline for <a href="poster.html">poster abstract</a> submission</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td><span class="date-old">October 13, 2026</span><br /><span class="date-new">November 2, 2026</span></td>
              <td>Deadline for camera-ready final papers</td>
              <td>Updated</td>
            </tr>
            <tr>
              <td>December 2&ndash;4, 2026</td>
              <td><a href="program.html">Conference</a> at {CONF_VENUE}</td>
              <td>Scheduled</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Registration</span>
        <h2>Registration Deadlines</h2>
      </div>
      <div class="table-wrap">
        <table class="date-table">
          <caption>Registration deadlines (Japan Standard Time)</caption>
          <thead>
            <tr>
              <th scope="col">Date</th>
              <th scope="col">Milestone</th>
              <th scope="col">Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>October 30, 2026</td>
              <td>Online <a href="registration.html">registration</a> opens (12:00 JST)</td>
              <td>Opened</td>
            </tr>
            <tr>
              <td><span class="date-old">November 6, 2026</span><br /><span class="date-old">November 13, 2026</span><br /><span class="date-new">November 20, 2026</span></td>
              <td>Early-bird registration deadline, and the close of online registration (23:59 JST)</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td>December 2&ndash;4, 2026</td>
              <td>On-site registration at INTEX Osaka</td>
              <td>Scheduled</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Registration

write("registration.html", "Registration",
      f"Registration information and fees for {CONF_TITLE}.",
hero("Registration", "Registration",
     "Online registration closed on November 20, 2026. On-site registration opens at INTEX Osaka on December 2.") +
f"""
  <main id="main">

    <section class="section">
      <!--
        ==========================================================================
        WEB CHAIR NOTE - revised fees, 2026-10-26 (confirmed 2026-10-28)
        Figures and notice wording supplied by the Program Chair, who then
        confirmed two points: the IEEE Member (non-student) rate is unchanged
        because the member rate is the baseline the others are set against,
        and the structure is three tiers, Early / Regular / On-site, with
        Regular and On-site priced the same.
        REGISTRATION_URL is the JTB Amarys site. It went live at 12:00 JST on
        2026-10-30 (one day earlier than the October 31 the Program Chair had
        first given); the Program Chair asked for the opening to be announced
        the same morning. Verified live that afternoon - the JTB page itself
        states "Registration From October 30 to November 20, 2026 in JST",
        which matches the regular deadline in the table below.

        EARLY BIRD EXTENDED, 2026-11-06. The JTB guide page (RegGuide_v3.aspx)
        contradicted itself on the night of the old deadline: its fee table and
        its "Deadline for Registration" section said November 13, while its
        "Payment Procedure" and "Cancellation Fee" sections still said
        November 6. The Program Chair confirmed November 13 is correct. The
        payment and cancellation blocks on JTB's own page were still showing
        November 6 when this was published - that page is JTB's, not ours.

        REGULAR TIER REMOVED, 2026-11-17, at the Program Chair's request:
        "Regular Registrationの項目をなくして、11/20までEarlyレジストレーション
        としてください。Earlyレジストレーションと、on-siteのみの扱いに変えます。"
        So there are now two rates, not three: Early Bird for every online
        registration up to 23:59 JST on November 20, and On-Site at the venue.
        The old Early Bird column kept its prices and took over the Regular
        column's November 20 date; the Regular column was deleted and On-Site
        prices are unchanged.

        Two consequences raised with the Program Chair the same day, both of
        them outside this repository:
          - The JTB site sells the Regular rate too. It has to be changed
            there as well, or the site and the page disagree on the price.
          - The old early-bird deadline was November 13 and today is the 17th,
            so anyone who registered in between was charged the Regular rate
            under rules this page published. That is a refund question for the
            committee and JTB, not a website question.

        ONLINE REGISTRATION CLOSED, 2026-11-20. Checked on the JTB site on
        2026-11-25 before changing this page: its top page now answers "Create
        My Page" with "Applications are currently not accepted", and its guide
        page shows the same two tiers we do, with the payment deadline struck
        through from November 6 to November 20. So JTB did carry the two-tier
        change through. This page no longer offers a registration button; the
        JTB link is kept only for people who already registered.
        ==========================================================================
      -->
      <div class="notice-box">
        <div class="notice-icon" aria-hidden="true">!</div>
        <div>
          <strong>Online registration closed on November 20, 2026</strong>
          <p>
            Registration is now possible <strong>on-site at INTEX Osaka only</strong>, from 08:30
            on December 2 to 18:00 on December 4, at the on-site rate shown below.
          </p>
          <p>
            Every online registration completed by the deadline was charged at the early-bird
            rate; the separate Regular rate was withdrawn on November 17.
          </p>
        </div>
      </div>

      <div class="notice-box">
        <div class="notice-icon" aria-hidden="true">!</div>
        <div>
          <strong>Notice of Revised Registration Fees &mdash; October 26, 2026</strong>
          <p>
            The registration fees previously published on this page have been revised to reflect
            IEEE requirements regarding member and non-member rates. Student registration fees have
            also been revised. The updated fees are shown in the table below.
          </p>
          <p>
            We apologize for any confusion these changes may cause.
          </p>
          <p>
            Registration deadlines are now confirmed and shown with the fees below.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="two-column">
        <div>
          <div class="section-heading">
            <span class="kicker">Register</span>
            <h2>Online Registration</h2>
          </div>
          <div class="prose">
            <p>
              Online registration ran through the conference registration site operated by JTB,
              from 12:00 JST on October 30 to <strong>23:59 JST on November 20, 2026</strong>.
              It is now <strong>closed</strong>, and the JTB site no longer accepts applications.
            </p>
            <p>
              <strong>You can still register on-site at INTEX Osaka</strong>, from 08:30 on
              December 2, at the on-site rate in the table below.
            </p>
            <p>
              If you registered online and have a question about your booking or payment, contact
              us at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.
            </p>
          </div>
        </div>

        <div class="card">
          <h3>Register on-site</h3>
          <p class="status-label">&#9679; Online registration closed</p>
          <p>
            The registration desk at INTEX Osaka is open from <strong>08:30 on December 2</strong>
            to <strong>18:00 on December 4, 2026</strong>.
          </p>
          <p>
            <a class="btn btn-primary btn-lg btn-block" href="venue.html">
              Venue &amp; Access &rarr;
            </a>
          </p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            The JTB site remains online for existing registrations:
            <a href="{REGISTRATION_URL}" target="_blank" rel="noopener noreferrer">{REGISTRATION_URL}</a>
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Fees</span>
        <h2>Registration Fees</h2>
        <p>
          All fees are shown in Japanese yen and include Japanese consumption tax. Deadlines are
          Japan Standard Time.
        </p>
      </div>

      <div class="table-wrap">
        <table class="date-table fee-table">
          <caption>IEEE ISR/SIAS 2026 registration fees (JPY)</caption>
          <thead>
            <tr>
              <th scope="col">Category</th>
              <th scope="col">Early Bird<br /><span class="fee-when">online, on or before 23:59, November 20, 2026</span></th>
              <th scope="col">On-Site<br /><span class="fee-when">08:30 December 2 to 18:00 December 4, 2026</span></th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">IEEE Member</th>
              <td>&yen;70,000</td>
              <td>&yen;80,000</td>
            </tr>
            <tr>
              <th scope="row">NECA Member</th>
              <td>&yen;70,000</td>
              <td>&yen;80,000</td>
            </tr>
            <tr>
              <th scope="row">Non-member</th>
              <td>&yen;85,000</td>
              <td>&yen;95,000</td>
            </tr>
            <tr>
              <th scope="row">IEEE Life Member</th>
              <td>Free</td>
              <td>Free</td>
            </tr>
            <tr>
              <th scope="row">IEEE Member (Student)</th>
              <td>&yen;35,000</td>
              <td>&yen;40,000</td>
            </tr>
            <tr>
              <th scope="row">Non-member (Student)</th>
              <td>&yen;43,000</td>
              <td>&yen;48,000</td>
            </tr>
            <tr>
              <th scope="row">Accompanying person</th>
              <td colspan="2">&yen;10,000 &mdash; same at every stage</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p style="color: var(--muted); font-size: 14px; margin-top: 14px;">
        There are two rates only. Everyone who registers online by November 20 pays the Early Bird
        rate; after that, registration is possible at the venue only, at the On-Site rate.
      </p>
    </section>

    <section class="section">
      <div class="grid-2">
        <article class="card">
          <h3>What registration includes</h3>
          <ul class="info-list">
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Access to all sessions</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Banquet</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Welcome party</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Coffee breaks and lunch</span></li>
          </ul>
        </article>

        <article class="card">
          <h3>Accompanying person</h3>
          <p>&yen;10,000. Includes the social and catering program:</p>
          <ul class="info-list">
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Banquet</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Welcome party</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Coffee breaks and lunch</span></li>
          </ul>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            <strong>Does not include access to the sessions.</strong>
          </p>
        </article>
      </div>

      <div class="notice-box info" style="margin-top: 24px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Receipts and the Japanese invoice system.</strong>
          <p>
            The IEEE ISR/SIAS 2026 Organizing Committee is not a registered invoice issuer, so
            receipts issued by the committee do not carry a Registration Number.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <!--
        ==========================================================================
        WEB CHAIR NOTE - author registration requirement, 2026-11-02
        Replaces the earlier "normally required to register" sentence. Raised to
        an attention box (was info) because it is a rule authors must act on,
        not a footnote.
        The Program Chair first wrote "under the Regular registration category",
        which collides with the "Regular" column of the fee table above - that
        column is a timing tier, so the phrase read as "Early Bird does not
        count", which is not what they meant. They confirmed the intent is
        student vs non-student and approved this wording on 2026-11-02.
        Note it does not list IEEE Life Member, who are non-student and free;
        raised with the Program Chair, unanswered. Do not add it unilaterally.
        ==========================================================================
      -->
      <div class="notice-box">
        <div class="notice-icon" aria-hidden="true">!</div>
        <div>
          <strong>Author registration &mdash; clarification</strong>
          <p>
            We apologize for the lack of clarity in our previous instructions.
          </p>
          <p>
            At least one author of each accepted paper must register under a
            <strong>non-student category</strong> (IEEE Member, NECA Member, or Non-member).
            Student registration does not satisfy this requirement.
          </p>
        </div>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Submission

write("submission.html", "Submission",
      f"Paper submission guidelines and deadlines for {CONF_TITLE}.",
hero("Paper Submission", "Paper Submission",
     "Paper format, length requirements, and the submission process for IEEE ISR/SIAS 2026.") +
f"""
  <main id="main">

    <section class="section">
      <!--
        ==========================================================================
        WEB CHAIR NOTE - submission system
        Opened August 6, 2026; closed September 5, 2026. SUBMIT_URL is the
        GENERIC IEEE RAS PaperPlaza entry page, which lists every open RAS
        conference. The link is kept so authors can sign in and view their own
        submission; it is no longer presented as a call to action.
        Notifications of acceptance were sent on October 20, 2026 (confirmed by
        the Program Chair; originally scheduled for October 18). Camera-ready
        deadline unchanged: November 2, 2026.
        ==========================================================================
      -->
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Paper submission is closed.</strong>
          <p>
            The submission deadline was <strong>September 5, 2026</strong>. Notifications of
            acceptance were sent on <strong>October 20, 2026</strong>. Camera-ready final papers are due
            <strong>November 2, 2026</strong>.
          </p>
        </div>
      </div>

      <div class="two-column">
        <div>
          <div class="section-heading">
            <span class="kicker">Requirements</span>
            <h2>Paper Requirements</h2>
          </div>

          <div class="card">
            <h3>At a glance</h3>
            <ul class="info-list">
              <li><span class="check" aria-hidden="true">&#10003;</span><span>The conference working language is <strong>English</strong>.</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Papers must be submitted electronically in <strong>PDF</strong> format.</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Initial submissions: <strong>2&ndash;4 page extended abstracts</strong>.</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Final manuscripts: <strong>4&ndash;6 pages</strong>, with up to two extra pages for an additional fee.</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>All papers are <strong>peer-reviewed</strong>.</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Accepted papers will be submitted for inclusion in <strong>IEEE Xplore</strong>, subject to meeting IEEE Xplore's scope and quality requirements.</span></li>
            </ul>
          </div>
        </div>

        <div class="card">
          <h3>Submission portal</h3>
          <p>
            Submission through <strong>IEEE RAS PaperPlaza</strong> closed on
            <strong>September 5, 2026</strong>. Authors can still sign in to PaperPlaza to view
            their own submission; select <strong>ISR-SIAS 2026</strong> from the conference list.
          </p>
          <p>
            <a class="btn btn-blue btn-block"
               href="{SUBMIT_URL}"
               target="_blank" rel="noopener noreferrer">
              Open IEEE RAS PaperPlaza
            </a>
          </p>
          <p>
            <a class="btn btn-blue btn-block" href="{CFP_PDF}" target="_blank" rel="noopener noreferrer">
              Download Call for Papers (PDF)
            </a>
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Templates</span>
        <h2>Manuscript Preparation</h2>
        <p>
          Authors should prepare manuscripts using the standard IEEE conference paper format.
        </p>
      </div>

      <div class="grid-3">
        <article class="card">
          <h3>IEEE templates</h3>
          <p>Use the official IEEE conference proceedings templates (LaTeX and Word).</p>
          <p>
            <a href="https://www.ieee.org/conferences/publishing/templates.html"
               target="_blank" rel="noopener noreferrer">IEEE author templates</a>
          </p>
        </article>

        <article class="card">
          <h3>Initial submission</h3>
          <p>
            A 2&ndash;4 page extended abstract in PDF, prepared in the IEEE conference format and written
            in English.
          </p>
        </article>

        <article class="card">
          <h3>Final manuscript</h3>
          <p>
            4&ndash;6 pages. Up to two additional pages are permitted for an extra fee, payable at
            registration.
          </p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Process</span>
        <h2>From Submission to Presentation</h2>
      </div>

      <div class="publication-flow">
        <div class="flow-item"><strong>Prepare</strong><span>Extended abstract, IEEE format</span></div>
        <div class="flow-item"><strong>Submit</strong><span>By September 5, 2026</span></div>
        <div class="flow-item"><strong>Review</strong><span>Peer review</span></div>
        <div class="flow-item"><strong>Notification</strong><span>October 20, 2026</span></div>
        <div class="flow-item"><strong>Camera-ready</strong><span>November 2, 2026</span></div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">FAQ</span>
        <h2>Frequently Asked Questions</h2>
      </div>

      <div class="faq">
        <details>
          <summary>How long should my initial submission be?</summary>
          <p>Initial submissions are 2&ndash;4 page extended abstracts in PDF format.</p>
        </details>

        <details>
          <summary>How long is the final manuscript?</summary>
          <p>
            Final manuscripts are 4&ndash;6 pages. Up to two extra pages are allowed for an additional fee.
          </p>
        </details>

        <details>
          <summary>Can I still submit a paper?</summary>
          <p>
            No. Submission closed on September 5, 2026. Papers already submitted through
            <a href="{SUBMIT_URL}" target="_blank" rel="noopener noreferrer">IEEE RAS PaperPlaza</a>
            have been reviewed, and notifications of acceptance were sent on October 20, 2026.
          </p>
        </details>

        <details>
          <summary>Will accepted papers be published in IEEE Xplore?</summary>
          <p>
            Accepted papers will be submitted for inclusion in IEEE Xplore, subject to meeting IEEE Xplore's
            scope and quality requirements.
          </p>
        </details>

        <details>
          <summary>Who should I contact with submission questions?</summary>
          <p>Please see the <a href="contact.html">Contact</a> page.</p>
        </details>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Program

# ------------------------------------------------------------------ Poster list
# The 18 accepted posters, from the General Chair's poster_session.html,
# received 2026-12-01. Titles, author lists, asterisks and the bracketed
# affiliations on Poster 1 are reproduced byte for byte from that file - these
# are people's names, so nothing here is tidied, not even the ALL CAPS title on
# Poster 12 or the capitalisation of individual names.
POSTERS = [
    (1,
     "A Study on Correlation Between Subjective NASA-TLX and Objective LF/HF Assessment in Evaluating Workers&#x27; Mentally and Practical Evaluation in SPS Process",
     "JAYI HAN* [DAIDO University], Eiji Ishikawa [Nagoya Institute of Technology], Kazunori Yamazaki [Daido University], Kazutsugu Suita [Daido University] (Japan)"),
    (2,
     "Causal Necessity and Attribution Framework for Suspect Prioritization in Anti-Money Laundering Transaction Networks",
     "Sol-Bee Lee, Inhyeok Kang, Jung-Hyok Kwon, Eui-Jik Kim* (Korea, South)"),
    (3,
     "FMEAuto: A Human-in-the-Loop Web Assistant for Failure Mode and Cause Analysis",
     "Ryunyi Lee*, Heeyoung Lee, Lee Seonggyun, YONGUK SHIN, Kyungwoo Song (Korea, South)"),
    (4,
     "Development and Initial Evaluation of Otsubone: A Conversational Robot for Workplace Communication",
     "Kenta Hatanaka, Takumi Saito, Tatsuya Agarie, Kousuke Miyako*, Kazunori Yamazaki, Keisuke Funahashi, Kazutsugu Suita, Yoshinori TAKEUCHI (Japan)"),
    (5,
     "Development and Future Perspectives of the IECEE CoPC Scheme toward an Internationally Comparable Framework for Personnel Competence",
     "Ikuo Maeda*, Toshiyuki Kajiya (Japan)"),
    (6,
     "Development, visualisation and generation of safety-related application software with SOFTEMA",
     "Albert Bohlscheid*, Andy Lungfiel, Martin Ulrich, Jan Zimmermann (Germany)"),
    (7,
     "The safety of mobile robots through Radar Protective Devices (RPDs) and associated challenges",
     "Thomas Seifen*, Torsten Borowski (Germany)"),
    (8,
     "An EEG-Driven Cognitive Digital Twin Framework for Adaptive Human-in-the-Loop Safety",
     "Min-Seo Kim, Hyoung-Gook Kim* (Korea, South)"),
    (9,
     "Visual Assistance for Teleoperation of Fine Wire Grasping",
     "Shuto Chikatani*, Yasumichi Aiyama (Japan)"),
    (10,
     "Semi-automatic teleoperation of a mobile manipulator for highly precise tasks",
     "Hideto Oi*, Yuto Kitsugi, Yasumichi Aiyama (Japan)"),
    (11,
     "Aspects for implementing robots with Power and Force Limitation in coexistent and collaborative Human-Robot Interaction application",
     "Jan Zimmermann* (Germany)"),
    (12,
     "SAFE DESIGN COMES FROM UNDERSTANDING THE OPERATOR",
     "Anders Rönngård*, Edward Stenman (Finland)"),
    (13,
     "5ZERO Manufacturing and Safety &amp; Security Initiatives by NECA -Background, Visions, Measures and Outcomes-",
     "Hiroo Kanamaru*, Saori Taketa, Satoru Koizumi, Shigemune Mitsugochi (Japan)"),
    (14,
     "Uncertainty-Aware Semantic Mapping for Robot Operation in Construction Environments",
     "Yuto Takehara*, Tomohito Takubo, Tetsuo Tsujioka, Kazuto Kamiyama (Japan)"),
    (15,
     "Instance-Level Change Detection for Reliable Robot Map Updates under Partial Occlusion",
     "Takeshi Yasui*, Tomohito Takubo, Tetsuo Tsujioka, Kazuto Kamiyama (Japan)"),
    (16,
     "Human-Guided Semantic Exploration through Vision-Language Models and Directional Cues",
     "Taisei Suzuki*, Tomohito Takubo, Tetsuo Tsujioka, Kazuto Kamiyama (Japan)"),
    (17,
     "A Vision-Based Intention Detection System Using a Wearable Robotic Hand",
     "Guyeol Jeong, Kyu Bum Kim, Kyu-Jin Cho* (Korea, South)"),
    (18,
     "Design of a Soft Robotic Glove for Joint-Selective Control",
     "Taehyun Kim, Kyu-Jin Cho* (Korea, South)"),
]

def _poster_rows(rows):
    return "\n".join(f"""            <tr>
              <th scope="row">{pid}</th>
              <td>
                <div class="poster-title">{title}</div>
                <div class="poster-authors">{authors}</div>
              </td>
            </tr>""" for pid, title, authors in rows)

poster_rows = _poster_rows(POSTERS)

write("poster.html", "Poster Presentation",
      f"Poster presentation submission and presentation details for {CONF_TITLE}.",
hero("Poster Presentation", "Poster Presentation",
     "Submission closed on November 20, 2026. Poster presenters: what to bring to Osaka is below.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - poster page
      Content confirmed by the General Chair (Tanigawa) on 2026-10-03, and
      checked against the live PaperPlaza entry for ISR-SIAS 2026 (ConfID 586)
      on the same day. PaperPlaza shows the "Poster Paper" track as open:
      opened 2026-09-22, deadlines 23:59:59 Pacific Time. The deadline has been
      extended four times by the Program Chair - 2026-10-25 to October 30,
      2026-11-05 to November 6, 2026-11-06 to November 13, and 2026-11-19 to
      November 20, which is the figure published here. The last one was already
      set in PaperPlaza when we were asked to publish it, which is the opposite
      order from the earlier extensions.

      November 20 is also the registration deadline, but that one is 23:59 JST
      and this one is 23:59:59 Pacific Time - about 17 hours apart. Do not
      merge the two dates into one sentence anywhere.

      The Important Dates rows show four dates, not five: the original
      October 25 was dropped from the struck-through chain to keep the cell
      readable. The full chain is in this note.

      CAUTION, carried over from 2026-11-05: PaperPlaza's own public change log
      for ConfID 586 lagged behind. On 2026-11-05 its newest Poster Paper
      entries were still dated 2026-10-28 (November 5, then November 3), with
      no sign of November 6. The deadline inside PaperPlaza is set by the
      Program Chair, not here. If authors report the system has closed, that is
      why; check the log before assuming the website is wrong.

      CLOSED on 2026-11-20; the Program Chair confirmed it on 2026-11-25 and
      this page now says so. No submit button and no PaperPlaza link for new
      abstracts. The page itself is kept, not deleted: it still explains what
      a poster contribution is, and poster presenters are sent from here to
      the presentation guidelines.

      CONFIRMED by the General Chair:
        - Submission goes through PaperPlaza, same as regular papers. A poster
          track already exists there; the website only needs to link to it.
        - Abstract limit is 2,000 characters. That is the hard limit of the
          PaperPlaza form. 400-500 words is only a rough guide.
        - No peer review. Titles, authors and abstracts are checked for sanity
          only.
        - Authors of regular papers that are not accepted (IEEE asked for a
          70-80% acceptance rate) will be offered a poster slot.
        - Registration fee is identical to oral presentation. No new category.
        - A0, one sheet. Already agreed with INTEX Osaka.
        - Abstract book carries poster number, title and authors only.

      SESSION DETAILS ADDED 2026-11-30, from the General Chair, together with
      assets/img/postersessionID.png, a layout he supplied. Published as he
      gave them:
        - Venue: Room 1 (Conference Hall).
        - Poster Session 1, Wed3WCH, Dec 2, 16:00-17:00.
        - Poster Session 2, Thu4TCH, Dec 3, 15:20-16:20.
        - Presenters are in one slot or in both. His wording, kept.
        - Poster ID = presentation number - 52.
      The 52 offset could NOT be checked against PaperPlaza: both poster
      sessions are listed there with a chair and no papers, so no presentation
      numbers exist to test it against. It is published on the General Chair's
      authority alone. The worked example ("53 is Poster ID 1") is only the
      arithmetic restated, not a confirmed case. If a presenter reports that
      the offset is wrong, this is the line to change.

      POSTER LIST ADDED 2026-12-01, from the General Chair's own
      poster_session.html (a page in the style of the Proceedings pages, with
      the same 18 posters in a Poster ID table). All 18 rows were parsed out of
      that file mechanically, not retyped: titles, author lists, asterisks and
      the bracketed affiliations that appear on Poster 1 only are byte for byte
      what he sent. Nothing was tidied - not the ALL CAPS title on Poster 12,
      not the capitalisation of individual names, not the inconsistent
      affiliations. These are people's names; if one is wrong, the committee
      corrects it in the source and we re-import.

      His file does not say what the asterisk means, so this page does not
      explain it either. By PaperPlaza convention it marks the presenting
      author, but that is not stated anywhere we have, so it is not claimed.

      The file assigns no poster to a session: one table of 18 covers both. The
      page therefore repeats the General Chair's own "either slot, or both"
      rather than guessing that all 18 are up for the whole conference.

      STILL UNVERIFIED after the list arrived: the "presentation number minus
      52" rule. His file gives Poster IDs and titles but no presentation
      numbers, and PaperPlaza still lists both poster sessions with a chair and
      no papers (re-checked 2026-12-01), so there is nothing to test the offset
      against. It is now secondary on the page - presenters are sent to the
      list, which is authoritative, and the arithmetic is given after it.

      CONFIRMED 2026-12-01, two sources agreeing: the session chairs, now on
      the page - Tetsuya Kimura (Nagaoka University of Technology) for Wed3WCH
      and Kazutsugu Suita (Daido University) for Thu4TCH - are given both in
      the General Chair's file and in PaperPlaza's content list.

      The board range 1-18 in the caption was read off the image, not stated by
      anyone; the General Chair's file now describes the same layout in its own
      alt text ("facing the screen", 1-6 right, 7-12 across the back by the
      coffee break area, 13-18 left), so the caption says "facing the screen"
      too. The image is still the only source for the entrances.

      TWO ITEMS ARE SUBMITTED: the abstract, typed into the PaperPlaza form
      (2,000 character limit), and a one-page PDF carrying the abstract and one
      representative figure. Confirmed by the Website Chair 2026-10-03.
      The General Chair's phrase "the system does not handle poster data"
      refers to the A0 poster itself, which the author prints and brings to the
      venue; it does not exempt the one-page PDF.
      ==========================================================================
    -->

    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Poster submission closed on November 20, 2026.</strong>
          <p>
            PaperPlaza is no longer accepting poster abstracts. If you are presenting a poster,
            see the <a href="presentation.html">presentation guidelines</a> for poster size and
            the <a href="program.html">program</a> for your session.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Overview</span>
        <h2>About the Poster Session</h2>
      </div>

      <div class="prose">
        <p>
          The poster session is for <strong>presentation and discussion</strong> rather than archival
          publication. It gives researchers a way to share work in progress, late-breaking results
          and industrial case studies, and to talk them through face to face with an audience in Osaka.
        </p>
        <p>
          Poster contributions are <strong>not peer-reviewed</strong>. Submitted titles, authors and
          abstracts are checked for scope and suitability only. Authors bring and mount their own
          poster at the venue; the A0 poster itself is never uploaded.
        </p>
        <p>
          <del>Authors whose regular paper is not accepted will be invited to present their work as a
          poster instead. If that applies to you, your title and author list are already on file and
          you do not need to submit again &mdash; you will be contacted directly.</del>
        </p>
        <p>
          <strong>Updated October 22, 2026.</strong> Authors of a paper that was not accepted who
          wish to take part in the poster session must make a <strong>new poster submission</strong>.
        </p>
        <p>
          There is currently a problem in the submission system affecting resubmission of
          non-accepted papers to the poster session. Once it is resolved, the Program Committee will
          contact the affected authors individually.
        </p>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">At the venue</span>
        <h2>What the Poster Session Looks Like</h2>
        <p>
          Each presenter stands by their A0 poster board and talks visitors through the work.
          Sessions are informal and conversation-driven &mdash; a good way to meet researchers and
          industry engineers working on robot safety.
        </p>
      </div>

      <div class="photo-grid">
        <img src="assets/img/poster-session-1.jpg" width="1400" height="1050" loading="lazy"
             alt="Attendees discussing posters with presenters at a poster session" />
        <img src="assets/img/poster-session-2.jpg" width="916" height="582" loading="lazy"
             alt="A presenter explaining a poster to a group of visitors" />
      </div>
      <p class="photo-caption">What a poster session looks like.</p>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">What to submit</span>
        <h2>Submission Requirements</h2>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3>1. Poster abstract</h3>
          <p>
            Typed directly into the PaperPlaza submission form, in English.
          </p>
          <ul class="info-list">
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>Maximum 2,000 characters</strong> &mdash; a hard limit set by the form</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>400&ndash;500 words</strong> as a rough guide</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>Title and full author list</span></li>
          </ul>
        </article>

        <article class="card">
          <h3>2. One-page PDF</h3>
          <p>
            Uploaded with the submission: a single page carrying the abstract and one figure.
          </p>
          <ul class="info-list">
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>About one page</strong>, free format</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>One representative figure</strong> or diagram</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span>PDF only</span></li>
          </ul>
        </article>
      </div>

      <div class="notice-box info" style="margin-top: 24px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>No IEEE template is required.</strong>
          <p>
            The one-page PDF is free format &mdash; it is read to check the content of your
            contribution, not typeset for publication, so it does not have to follow the IEEE
            conference paper format. Your A0 poster is a separate thing: print it yourself and bring
            it to the venue. Posters are not published in IEEE Xplore.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">How to submit</span>
        <h2>Submission Portal</h2>
      </div>

      <div class="two-column">
        <div>
          <div class="card">
            <h3>Step by step</h3>
            <ul class="info-list">
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Open <strong>IEEE RAS PaperPlaza</strong> using the button</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Find <strong>ISR-SIAS 2026</strong> in the conference list</span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Follow <strong>Submit a contribution to ISR-SIAS 2026</strong></span></li>
              <li><span class="check" aria-hidden="true">&#10003;</span><span>Choose the <strong>Poster Paper</strong> submission type</span></li>
            </ul>
          </div>
        </div>

        <div class="card">
          <h3>Submission has closed</h3>
          <p>
            The poster track closed on <strong>November 20, 2026</strong>.
          </p>
          <p>
            <a class="btn btn-primary btn-lg btn-block" href="presentation.html">
              Presentation Guidelines &rarr;
            </a>
          </p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            Poster size, board width and what to bring to Osaka.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Schedule</span>
        <h2>Poster Deadlines</h2>
      </div>

      <div class="table-wrap">
        <table class="date-table">
          <caption>Poster schedule for IEEE ISR/SIAS 2026</caption>
          <thead>
            <tr>
              <th scope="col">Date</th>
              <th scope="col">Milestone</th>
              <th scope="col">Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>September 22, 2026</td>
              <td>Poster submission opens on PaperPlaza</td>
              <td>Opened</td>
            </tr>
            <tr>
              <td><span class="date-old">October 30, 2026</span><br /><span class="date-old">November 6, 2026</span><br /><span class="date-old">November 13, 2026</span><br /><span class="date-new">November 20, 2026</span></td>
              <td>Deadline for poster abstract submission</td>
              <td>Closed</td>
            </tr>
            <tr>
              <td>December 2&ndash;4, 2026</td>
              <td>Poster session at INTEX Osaka</td>
              <td>Scheduled</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p style="color: var(--muted); font-size: 14px; margin-top: 14px;">
        All PaperPlaza deadlines are 23:59:59 Pacific Time. Posters are not peer-reviewed, so there is
        no separate acceptance notification. See <a href="dates.html">Important Dates</a> for the
        full-paper schedule.
      </p>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">When and where</span>
        <h2>Your Poster Session</h2>
        <p>
          Both poster sessions are held in <strong>Room 1 (Conference Hall)</strong>. Presentations take
          place in either of the time slots below, or in both.
        </p>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3>Poster Session 1</h3>
          <p><strong>Wednesday, December 2, 2026</strong><br />16:00&ndash;17:00</p>
          <p style="color: var(--muted); font-size: 14px;">
            Day 1 &middot; session Wed3WCH<br />
            Chair: Tetsuya Kimura, Nagaoka University of Technology
          </p>
        </article>

        <article class="card">
          <h3>Poster Session 2</h3>
          <p><strong>Thursday, December 3, 2026</strong><br />15:20&ndash;16:20</p>
          <p style="color: var(--muted); font-size: 14px;">
            Day 2 &middot; session Thu4TCH<br />
            Chair: Kazutsugu Suita, Daido University
          </p>
        </article>
      </div>

      <div class="notice-box info" style="margin-top:22px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Find your Poster ID in the list further down this page.</strong>
          <p>
            Put your poster on the board carrying your own Poster ID in the layout below &mdash; please
            do not use the first free board you come to. Your Poster ID is also your presentation number
            minus 52: presentation number 53 is Poster ID 1, 54 is Poster ID 2, and so on.
          </p>
          <p>
            <a href="#poster-list">Jump to the poster list &rarr;</a>
          </p>
        </div>
      </div>

      <figure class="venue-map" style="margin-top:22px;">
        <a href="assets/img/postersessionID.png" target="_blank" rel="noopener noreferrer">
          <img src="assets/img/postersessionID.png" width="1700" height="1598" loading="lazy"
               alt="Layout of the poster session in Room 1, the Conference Hall. The screen is at the
                    front. Numbered poster boards run around three sides of the seating: 1 to 6 down the
                    right-hand wall, 7 to 12 across the back above the coffee break area, and 13 to 18
                    up the left-hand wall, which has three entrances. A fourth entrance is on the right,
                    beside board 7." />
        </a>
        <figcaption>
          Open the layout to see it full size. Facing the screen, boards are numbered 1&ndash;18 around
          the edge of the room: <strong>1&ndash;6</strong> along the right-hand wall,
          <strong>7&ndash;12</strong> across the back by the coffee break area, and
          <strong>13&ndash;18</strong> along the left-hand wall, where three of the four entrances are.
        </figcaption>
      </figure>
    </section>

    <section class="section" id="poster-list">
      <div class="section-heading">
        <span class="kicker">Poster list</span>
        <h2>Poster Presentations</h2>
        <p>
          Eighteen posters, listed by the Poster ID of the board they go on. The list is not split
          between the two sessions: presenters take part in either slot, or in both.
        </p>
      </div>

      <div class="table-wrap">
        <table class="date-table poster-table">
          <caption>Accepted posters for IEEE ISR/SIAS 2026, by Poster ID</caption>
          <thead>
            <tr>
              <th scope="col">Poster ID</th>
              <th scope="col">Title and authors</th>
            </tr>
          </thead>
          <tbody>
{poster_rows}
          </tbody>
        </table>
      </div>

      <p style="color: var(--muted); font-size: 14px; margin-top: 14px;">
        Titles and author lists are reproduced from the committee's poster list without change. If
        your name, affiliation or title is wrong there, write to
        <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> rather than correcting it on the day.
      </p>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">At the venue</span>
        <h2>Presenting Your Poster</h2>
        <p>
          Poster boards are provided at INTEX Osaka. Presenters bring and mount their own poster and
          stand with it during the session.
        </p>
      </div>

      <div class="grid-3">
        <article class="card">
          <h3>Poster size</h3>
          <p><strong>A0, one sheet</strong> per contribution.</p>
          <p style="color: var(--muted); font-size: 14px;">
            841 &times; 1189 mm, on a 900 mm wide board. Agreed with INTEX Osaka.
            More in the <a href="presentation.html">presentation guidelines</a>.
          </p>
        </article>

        <article class="card">
          <h3>Bring your own poster</h3>
          <p>The A0 poster is not uploaded and not printed for you. Print it in advance and bring it with you.</p>
        </article>

        <article class="card">
          <h3>Registration</h3>
          <p>Poster presenters pay the <a href="registration.html">same registration fee</a> as oral presenters.</p>
          <p style="color: var(--muted); font-size: 14px;">There is no poster-only category.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Publication</span>
        <h2>Abstract Book</h2>
      </div>

      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Posters are listed by number, title and authors.</strong>
          <p>
            The conference abstract book carries the poster number, the title and the author list for
            each poster. Poster contributions are not peer-reviewed full papers and are
            <strong>not submitted to IEEE Xplore</strong>. Authors who want an archival publication
            should use the <a href="submission.html">regular paper track</a>.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">FAQ</span>
        <h2>Frequently Asked Questions</h2>
      </div>

      <div class="faq">
        <details>
          <summary>How long should the poster abstract be?</summary>
          <p>
            The PaperPlaza form accepts at most 2,000 characters, and that is the real limit.
            400&ndash;500 words is given as a rough guide, but if your text exceeds 2,000 characters
            the form will not accept it.
          </p>
        </details>

        <details>
          <summary>Are poster submissions peer-reviewed?</summary>
          <p>
            No. Titles, authors and abstracts are checked for scope and suitability only. There is no
            review process and no separate acceptance notification.
          </p>
        </details>

        <details>
          <summary>My regular paper was not accepted. Can I present a poster?</summary>
          <p>
            Yes, but you must make a new poster submission. Your earlier paper entry is not carried
            over into the poster session.
          </p>
          <p>
            There is currently a problem in the submission system affecting this. Once it is
            resolved, the Program Committee will contact the affected authors individually.
          </p>
        </details>

        <details>
          <summary>Do I upload my A0 poster to the submission system?</summary>
          <p>
            No. You upload a one-page PDF with your abstract and one figure. The A0 poster itself is
            never uploaded &mdash; print it yourself and bring it to INTEX Osaka.
          </p>
        </details>

        <details>
          <summary>Will my poster be published in IEEE Xplore?</summary>
          <p>
            No. The conference abstract book lists the poster number, title and authors. Posters are
            not submitted to IEEE Xplore.
          </p>
        </details>

        <details>
          <summary>Is the registration fee lower for poster presenters?</summary>
          <p>
            No. Registration is for attending the conference, so the fee is the same whether you
            present orally, present a poster, or do not present at all. See
            <a href="registration.html">Registration</a>.
          </p>
        </details>

        <details>
          <summary>Who should I contact about poster submissions?</summary>
          <p>
            Write to <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
            and state that your enquiry concerns the poster session.
          </p>
        </details>
      </div>
    </section>

  </main>
""")

write("program.html", "Program",
      f"Program at a glance, session schedule and rooms for {CONF_TITLE}.",
hero("Program", "Conference Program",
     "Program at a glance for the three conference days at INTEX Osaka.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - program at a glance

      REBUILT 2026-11-30 from the General Chair's workbook
      "4_Program261124(最終版2).xlsx" (final version 2, dated 2026-11-24),
      sent for publication. It replaces conference_program_rooms_r6.xlsx and
      everything derived from it.

      POSTER LINKS CHANGED 2026-12-01. The two poster cells used to link to
      their PaperPlaza session anchors, like every other session name here.
      Those anchors exist and still resolve, but PaperPlaza lists both poster
      sessions with a chair and no papers, so the link led nowhere useful. They
      now go to poster.html#poster-list, the 18-poster table the General Chair
      sent, which is what the PaperPlaza link gives for every other row. If
      PaperPlaza ever publishes the posters, there is no need to change back:
      our own list carries the board numbers, which PaperPlaza would not.
      The old targets, for the record:
        Wed3WCH - ISR26_ContentListWeb_1.html#wed3wch
        Thu4TCH - ISR26_ContentListWeb_2.html#thu4tch

      PaperPlaza was checked the same day and agrees with the workbook in
      full - session codes, session titles and times alike. Its page is
      stamped "Last updated on November 30, 2026", so the two sources have
      converged and there is nothing left to reconcile. Every anchor linked
      below (#wed1wch, #wed2w1 ... #fri3fph) was confirmed to exist on the
      three content-list pages before being used.

      WHAT CHANGED from the version this replaces:

        - Session codes. Were Wed2WA / Thu1TA / Fri2FA; now Wed2W1 / Thu1T1 /
          Fri2F1. The old codes no longer exist in either source. Every link
          was updated with them.

        - Rooms. Were four columns (Room A, Room B, Conference Hall, Party
          Hall). The workbook has three: Room 1, which IS the Conference
          Hall, Room 2, which is Rooms C and D, and the hotel. Room A and
          Room B do not appear in the final program at all.

        - The social events are not at INTEX Osaka. The welcome party, the
          conference lunch, the banquet and the award luncheon are all at the
          Grand Prince Hotel Osaka Bay, and each cell names the room there.
          This is new: the site had been placing them in a "Party Hall" at
          the conference venue.

        - "Party Hall", the room PaperPlaza prints against Fri3FPH, is that
          hotel's Prince Ballroom (3F), not a room at INTEX Osaka. That
          closes a question open since 2026-11-26.

        - Dec 3, 12:00-13:20 was a bare "Lunch"; it is the Conference Lunch
          at the hotel, The Cafe (1F).

      THE DECEMBER 4 GAP IS SETTLED. 12:00-12:40 had been blank and
      unexplained for weeks, and both sources showed it. The closing block is
      at the hotel, so the gap is the time to get there. The page now says so.
      The wording is deliberately advice ("allow this time to get there")
      rather than a claim about the committee's intent, which neither source
      states.

      Our "Harware" -> "Hardware" correction is retired: the workbook and
      PaperPlaza now both spell Wed2W2 "Control Technologies and Hardware
      Design" correctly at the source.

      ROOM NAMING, UNRESOLVED BUT DEFERRED TO THE COMMITTEE. The workbook
      heads the grid "All sessions and opening ceremony take place at B Zone
      (2F), Hall 5, INTEX Osaka", and that wording is now used here and on
      venue.html. It is the organizers' name for that floor, not INTEX
      Osaka's: INTEX reserve "Hall 5 Zone B" for a ground-floor exhibition
      hall of 1,625 sqm and give no 2F anything that name. This was raised
      with the General Chair on 2026-11-26 and he has restated it since, in
      this workbook, so it is published as the committee writes it. If
      attendees start arriving downstairs, this is the reason.
      ==========================================================================
    -->
    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>The detailed technical program is now published.</strong>
          <p>
            Paper titles, authors, abstracts and presentation times are on IEEE RAS PaperPlaza.
            Every session name in the tables below links straight to it, except the two poster
            sessions, which link to the
            <a href="poster.html#poster-list">poster list on this site</a> because PaperPlaza does
            not carry the posters:
            <a href="{PP}ISR26_ContentListWeb_1.html" target="_blank" rel="noopener noreferrer">Wednesday</a>,
            <a href="{PP}ISR26_ContentListWeb_2.html" target="_blank" rel="noopener noreferrer">Thursday</a>,
            <a href="{PP}ISR26_ContentListWeb_3.html" target="_blank" rel="noopener noreferrer">Friday</a>,
            and the
            <a href="{PP}ISR26_AuthorIndexWeb.html" target="_blank" rel="noopener noreferrer">author index</a>
            and
            <a href="{PP}ISR26_KeywordIndexWeb.html" target="_blank" rel="noopener noreferrer">keyword index</a>.
            The program is tentative and subject to change.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Schedule</span>
        <h2>Program at a Glance</h2>
        <p>
          All sessions and the opening ceremony take place in <strong>B Zone (2F), Hall 5</strong>, at
          <a href="venue.html">INTEX Osaka</a>. The welcome party, the conference lunch, the banquet and
          the award luncheon are at the <strong>Grand Prince Hotel Osaka Bay</strong>. Times are local
          (Japan Standard Time). Session names link to the papers in that session on
          <a href="{PP}ISR26_ProgramAtAGlanceWeb.html" target="_blank" rel="noopener noreferrer">PaperPlaza</a>,
          and the two poster sessions link to the
          <a href="poster.html#poster-list">list of posters and board numbers</a>.
        </p>
      </div>

      <h3 id="day1">Day 1 &mdash; Wednesday, December 2, 2026</h3>
      <div class="table-wrap">
        <table class="date-table program-grid">
          <caption>Program at a glance &mdash; December 2, 2026</caption>
          <thead>
            <tr><th scope="col">Time</th><th scope="col">Room 1<span class="th-sub">Conference Hall</span></th><th scope="col">Room 2<span class="th-sub">Rooms C and D</span></th><th scope="col">Grand Prince Hotel<span class="th-line">Osaka Bay</span></th></tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">13:20&ndash;14:00</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_1.html#wed1wch">Opening Ceremony</a>
                  <span class="session-code">Wed1WCH</span></td>
              <td></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">14:20&ndash;15:40</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_1.html#wed2w1">Active and Passive Safety Systems</a>
                  <span class="session-code">Wed2W1</span></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_1.html#wed2w2">Control Technologies and Hardware Design</a>
                  <span class="session-code">Wed2W2</span></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">15:40&ndash;16:00</th>
              <td colspan="3" class="slot-break">Break</td>
            </tr>
            <tr>
              <th scope="row">16:00&ndash;17:00</th>
              <td><a href="poster.html#poster-list">Poster Session 1</a>
                  <span class="session-code">Wed3WCH</span></td>
              <td></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">18:00&ndash;20:00</th>
              <td></td>
              <td></td>
              <td>Welcome Party
                  <span class="session-room">Prince Ballroom (3F)</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h3 id="day2">Day 2 &mdash; Thursday, December 3, 2026</h3>
      <div class="table-wrap">
        <table class="date-table program-grid">
          <caption>Program at a glance &mdash; December 3, 2026</caption>
          <thead>
            <tr><th scope="col">Time</th><th scope="col">Room 1<span class="th-sub">Conference Hall</span></th><th scope="col">Room 2<span class="th-sub">Rooms C and D</span></th><th scope="col">Grand Prince Hotel<span class="th-line">Osaka Bay</span></th></tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">09:00&ndash;10:20</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu1t1">Human Factors 1</a>
                  <span class="session-code">Thu1T1</span></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu1t2">Robotics and Automation 1</a>
                  <span class="session-code">Thu1T2</span></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">10:20&ndash;10:40</th>
              <td colspan="3" class="slot-break">Break</td>
            </tr>
            <tr>
              <th scope="row">10:40&ndash;12:00</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu2t1">Human Factors 2</a>
                  <span class="session-code">Thu2T1</span></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu2t2">Robotics and Automation 2</a>
                  <span class="session-code">Thu2T2</span></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">12:00&ndash;13:20</th>
              <td></td>
              <td></td>
              <td>Conference Lunch
                  <span class="session-room">The Cafe (1F)</span></td>
            </tr>
            <tr>
              <th scope="row">13:20&ndash;15:00</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu3t1">Human-Robot Interaction/Collaboration</a>
                  <span class="session-code">Thu3T1</span></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_2.html#thu3t2">Intelligent Transportation Systems</a>
                  <span class="session-code">Thu3T2</span></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">15:00&ndash;15:20</th>
              <td colspan="3" class="slot-break">Break</td>
            </tr>
            <tr>
              <th scope="row">15:20&ndash;16:20</th>
              <td><a href="poster.html#poster-list">Poster Session 2</a>
                  <span class="session-code">Thu4TCH</span></td>
              <td></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">16:20&ndash;16:40</th>
              <td colspan="3" class="slot-break">Break</td>
            </tr>
            <tr>
              <th scope="row">16:40&ndash;17:40</th>
              <td><a href="plenary.html#talk1">Plenary Talk 1</a>
                  <span class="session-code">Thu5TCH</span></td>
              <td></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">19:00&ndash;21:00</th>
              <td></td>
              <td></td>
              <td>Banquet
                  <span class="session-room">Crystal Ballroom (2F)</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h3 id="day3">Day 3 &mdash; Friday, December 4, 2026</h3>
      <div class="table-wrap">
        <table class="date-table program-grid">
          <caption>Program at a glance &mdash; December 4, 2026</caption>
          <thead>
            <tr><th scope="col">Time</th><th scope="col">Room 1<span class="th-sub">Conference Hall</span></th><th scope="col">Room 2<span class="th-sub">Rooms C and D</span></th><th scope="col">Grand Prince Hotel<span class="th-line">Osaka Bay</span></th></tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">09:20&ndash;10:20</th>
              <td><a href="plenary.html#talk2">Plenary Talk 2</a>
                  <span class="session-code">Fri1FCH</span></td>
              <td></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">10:20&ndash;10:40</th>
              <td colspan="3" class="slot-break">Break</td>
            </tr>
            <tr>
              <th scope="row">10:40&ndash;12:00</th>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_3.html#fri2f1">Virtual Reality and Recognition</a>
                  <span class="session-code">Fri2F1</span></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_3.html#fri2f2">Software Design and Systems</a>
                  <span class="session-code">Fri2F2</span></td>
              <td></td>
            </tr>
            <tr>
              <th scope="row">12:00&ndash;12:40</th>
              <td colspan="3" class="slot-break">Allow this time to get to the hotel</td>
            </tr>
            <tr>
              <th scope="row">12:40&ndash;14:00</th>
              <td></td>
              <td></td>
              <td><a target="_blank" rel="noopener noreferrer" href="{PP}ISR26_ContentListWeb_3.html#fri3fph">Award Luncheon &middot; Closing Ceremony</a>
                  <span class="session-code">Fri3FPH</span>
                  <span class="session-room">Prince Ballroom (3F)</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="section">
      <div class="grid-2">
        <article class="card">
          <h3>Plenary talks</h3>
          <p>
            Two plenary talks in the Conference Hall, on December 3 and December 4.
            Titles, speakers and abstracts are on the
            <a href="plenary.html">plenary talks page</a>.
          </p>
        </article>
        <article class="card">
          <h3>Parallel sessions</h3>
          <p>
            Oral sessions run in parallel in <strong>Room 1</strong>, which is the Conference Hall,
            and <strong>Room 2</strong>, which is Rooms C and D. Session codes run Wed2W1, Thu1T2 and
            so on &mdash; the same codes you will see on the door and on PaperPlaza.
          </p>
        </article>
        <article class="card">
          <h3>Poster sessions</h3>
          <p>
            Two poster sessions are held in the Conference Hall, on December 2 and December 3.
            The <a href="poster.html#poster-list">poster list</a> gives every poster with the board
            it goes on, and <a href="presentation.html">presentation guidelines</a> gives the
            poster size.
          </p>
        </article>
        <article class="card">
          <h3>Social program</h3>
          <p>
            The Welcome Party on December 2, the Banquet on December 3, and both the conference lunch
            and the award luncheon are at the <strong>Grand Prince Hotel Osaka Bay</strong> &mdash; not
            at INTEX Osaka. Each is listed above with its room.
          </p>
        </article>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Plenary talks

write("plenary.html", "Plenary Talks",
      f"Plenary talks, speakers and abstracts for {CONF_TITLE}.",
hero("Program", "Plenary Talks",
     "Two plenary talks in the Conference Hall at INTEX Osaka.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - plenary talks
      Created 2026-11-11 from the two manuscripts the General Chair sent for
      publication (3_8_PlenaryTalk1.docx, 3_8_PlenaryTalk2.docx). Titles,
      times, chairs, affiliations, biographies and abstracts below are their
      text, reflowed into HTML and not rewritten. If a correction is needed,
      correct it against those files. Two presentational changes were made and
      nothing else: the "fields of specialization" bullets are set in sentence
      case rather than Title Case, and the 2006 award reads "Minister of
      Health, Labour and Welfare", the ministry's own English spelling, where
      the manuscript has "Labor".

      Speaker photographs come from the same two files
      (assets/img/plenary-pilz.jpg, assets/img/plenary-mukaidono.jpg; the
      second was converted from PNG to JPEG to cut its weight). They were
      supplied for publication on this site.

      Times here are the manuscripts' own: Talk 1 on December 3, 16:40-17:40;
      Talk 2 on December 4, 09:20-10:20. Talk 1 did NOT match the program
      grid, which had 17:00-18:00 after a 40-minute break - a known fault from
      the workbook's skipped 16:40 row. program.html was changed to agree with
      the manuscript, so if the Program Chair restores 17:00-18:00, change
      both pages, not one.

      The order of the awards and the "many other honors and awards" line in
      Talk 2 are as written by the General Chair; the honours are listed in
      the manuscript's order, not reordered by us.
      ==========================================================================
    -->

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Overview</span>
        <h2>Two Plenary Talks</h2>
        <p>
          Both plenary talks are held in the <a href="venue.html">Conference Hall</a> at INTEX
          Osaka. Times are local (Japan Standard Time). See the
          <a href="program.html">program at a glance</a> for the full schedule.
        </p>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3><a href="#talk1">Plenary Talk 1</a></h3>
          <p><strong>A European View on Humanoid Safety and Security</strong></p>
          <p style="color: var(--muted); font-size: 15px; margin-bottom: 0;">
            Thomas Pilz, Pilz GmbH &amp; Co. KG<br />
            Thursday, December 3, 2026 &middot; 16:40&ndash;17:40
          </p>
        </article>

        <article class="card">
          <h3><a href="#talk2">Plenary Talk 2</a></h3>
          <p><strong>Toward the Establishment of Positive Safety</strong></p>
          <p style="color: var(--muted); font-size: 15px; margin-bottom: 0;">
            Masao Mukaidono, IGSAP &middot; Meiji University<br />
            Friday, December 4, 2026 &middot; 09:20&ndash;10:20
          </p>
        </article>
      </div>
    </section>

    <section class="section" id="talk1">
      <div class="section-heading">
        <span class="kicker">Plenary Talk 1</span>
        <h2>A European View on Humanoid Safety and Security</h2>
      </div>

      <ul class="plenary-meta">
        <li><strong>Thursday, December 3, 2026</strong></li>
        <li>16:40&ndash;17:40</li>
        <li>Conference Hall</li>
        <li>Chair: Kazutsugu Suita, Daido University, Japan</li>
      </ul>

      <div class="plenary-speaker">
        <figure class="plenary-photo">
          <img src="assets/img/plenary-pilz.jpg" width="275" height="413"
               alt="Thomas Pilz" loading="lazy" />
        </figure>
        <div class="plenary-bio">
          <h3 class="name">Thomas Pilz</h3>
          <p class="affil">Pilz GmbH &amp; Co. KG, Managing Partner</p>

          <h4>Professional background</h4>
          <ul>
            <li><strong>1995</strong> &mdash; Degree in Business Administration, University of Passau</li>
            <li><strong>1996</strong> &mdash; Responsible for Pilz Automation Safety L.P.</li>
            <li><strong>2005</strong> &mdash; Managing Partner of Pilz GmbH &amp; Co. KG</li>
          </ul>

          <h4>Fields of specialization</h4>
          <ul>
            <li>Functional safety and safe automation</li>
            <li>Industrial security</li>
            <li>Research and development in automation technology</li>
            <li>Artificial intelligence for safety-critical applications</li>
            <li>Standardization and regulatory frameworks</li>
            <li>Autonomous industrial systems</li>
          </ul>
        </div>
      </div>

      <div class="prose plenary-abstract">
        <h3>Abstract</h3>
        <p>
          Humanoid Robotics as well as Service Robotics has its roots in Japan, Korea and China.
          Here researchers enjoyed the freedom and marketplace to introduce a new species of
          robots. The key enabler of this technology is so-called autonomy and the ability to
          integrate artificial intelligence into a machine that allows the machine to adapt to the
          environment it is put in. As a result, we see how robots can climb mountains carrying an
          egg or a watermelon, how robots do 100-meter sprints or support a customer at check in in
          a hotel or when ordering a meal in a restaurant.
        </p>
        <p>
          All this progress is intended to increase the well-being of us humans. So far so good
          &mdash; but how about Safety? How about Security? How about regulations for those that
          develop and use such machines? These questions have heavily influenced the progress of
          this technology in Europe. Here the approach &ldquo;regulate first, develop later&rdquo;
          has generated a list of European laws that now make those who develop for the European
          Market rethink the value of Safety and Security. With safety, we have had good experience
          in Europe, whether it is in the public sector, the agricultural sector, the medical sector
          or the industrial sector. We have learned how to meet the requirement that a machine shall
          not harm a human, intentionally or accidentally. We have developed concepts to allow us to
          operate industrial robots safely, resulting in well-being at the workplace.
        </p>
        <p>
          But how about AI and Safety? How about Safety when you cannot calculate anymore the
          percentage of an undetected dangerous failure, because humans do not understand how AI
          comes to its results? This is a huge challenge when one knows that stability of a
          two-legged humanoid, a safety function, today is only possible when AI is used. But only
          in Europe because there NIS 2, AI Act, CRA and Machine Safety Act give the legal framework
          that needs to be followed when developing and bringing autonomous products to market like
          Service Robots, whether they have the humanoid form or the shape of an animal or a sweet
          little scooter.
        </p>
        <p>
          International Standards are being drafted as we speak in order to give manufacturers and
          developers guidance on how to meet legal compliance. Once met, we can again rest assured
          that we have safe machines surrounding us in public life and work life with the
          expectation of safety fostering well-being.
        </p>
        <p>
          With this achievement we now need to look at Security &mdash; the only protection against
          malicious humans who want to destroy the wealth and well-being of modern digital
          societies. Here is the true challenge to keep humans secure so well-being can prosper!
        </p>
        <p>
          The European answer to this is NIS2 and CRA. For the developer, it means that now Security
          and its effects of availability and reaction times need to be considered. A challenge that
          used to be the challenge of Safety alone.
        </p>
        <p>
          Now Safety has a running mate: Security. Only with both functions implemented properly can
          we trust that the new era of autonomous machines will promise safety and well-being to
          society as a whole.
        </p>
      </div>
    </section>

    <section class="section" id="talk2">
      <div class="section-heading">
        <span class="kicker">Plenary Talk 2</span>
        <h2>Toward the Establishment of Positive Safety</h2>
      </div>

      <ul class="plenary-meta">
        <li><strong>Friday, December 4, 2026</strong></li>
        <li>09:20&ndash;10:20</li>
        <li>Conference Hall</li>
        <li>Chair: Tamio Tanikawa, AIST, Japan</li>
      </ul>

      <div class="plenary-speaker">
        <figure class="plenary-photo">
          <img src="assets/img/plenary-mukaidono.jpg" width="309" height="413"
               alt="Masao Mukaidono" loading="lazy" />
        </figure>
        <div class="plenary-bio">
          <h3 class="name">Masao Mukaidono</h3>
          <p class="affil">
            The Institute of Global Safety Promotion (IGSAP), Honorary Chairman<br />
            Meiji University, Professor Emeritus<br />
            Railway Technical Research Institute, Chairman
          </p>

          <h4>Professional background</h4>
          <ul>
            <li><strong>1989</strong> &mdash; Professor, Department of Information Science, School of
                Science and Technology, Meiji University</li>
            <li><strong>2013</strong> &mdash; Professor Emeritus, Meiji University (current)</li>
            <li><strong>2014</strong> &mdash; Advisor, Meiji University (current)</li>
          </ul>

          <h4>Honors and awards</h4>
          <ul>
            <li><strong>2006</strong> &mdash; Distinguished Service Award from the Minister of
                Health, Labour and Welfare</li>
            <li><strong>2015</strong> &mdash; Reliability Engineering Award, IEEE Reliability Society
                Japan Chapter</li>
            <li><strong>2015</strong> &mdash; Prime Minister&rsquo;s Award for Distinguished Safety
                Service</li>
            <li><strong>2021</strong> &mdash; The Order of the Sacred Treasure, Gold Rays with Neck
                Ribbon</li>
          </ul>
          <p class="plenary-more">He has received many other honors and awards.</p>

          <h4>Fields of specialization</h4>
          <ul>
            <li>Safety studies &mdash; machine safety, product safety, occupational safety and
                consumer safety</li>
            <li>Informatics &mdash; fuzzy theory, artificial intelligence and informatics
                education</li>
            <li>Logic &mdash; mathematical logic, many-valued logic and fuzzy logic</li>
          </ul>
        </div>
      </div>

      <div class="prose plenary-abstract">
        <h3>Abstract</h3>
        <p>
          Safety activities, including those in occupational safety and health, have traditionally
          focused on reducing risks and preventing accidents through technical, organizational, and
          human approaches. These efforts seek to reduce undesirable outcomes, representing a
          movement from negative conditions toward zero. Although positive approaches have also been
          pursued in safety practice, this lecture proposes the concept of &ldquo;Positive
          Safety&rdquo; as a framework that integrates both approaches.
        </p>
        <p>
          In this lecture, safety activities aimed at reducing hazards and risks are termed
          &ldquo;Foundational Safety,&rdquo; while those aimed at creating desirable conditions and
          values are termed &ldquo;Creative Safety.&rdquo; Specifically, Creative Safety seeks to
          create conditions through safety activities in which people can exercise their abilities
          with a sense of agency, grow, experience peace of mind, and find fulfillment in their
          work. This represents a movement from zero toward positive conditions. Here,
          &ldquo;zero&rdquo; is a conceptual reference point indicating a state in which the risk of
          harm is at an acceptable level; it does not mean zero risk. This lecture proposes a
          systematic framework for Positive Safety that integrates Foundational Safety and Creative
          Safety.
        </p>
        <p>
          Positive Safety expands the concept of safety in two directions. The first incorporates
          Creative Safety alongside Foundational Safety. The second broadens its scope from physical
          safety to four domains of safety-related value: safety, health, peace of mind, and
          well-being, with physical safety as their foundation.
        </p>
        <p>
          While individual technologies that enhance positive outcomes are advancing, further
          research is needed to develop a framework for integrating, designing, and evaluating them
          from the perspective of Positive Safety. Rapid advances in information and communication
          technology (ICT) offer new opportunities to pursue this research. In this context,
          Collaborative Safety provides an important link to Positive Safety. It seeks to ensure
          safety through mutual information sharing and coordination among humans, machines, and
          their environment, and is addressed in the recently published IEC Guide 127:2026. For
          example, human&ndash;robot collaboration can reduce hazards while also enhancing
          people&rsquo;s freedom of action and agency.
        </p>
        <p>
          The ultimate purpose of safety is to enable people to work and live in a safe environment,
          in good health, with peace of mind, and with a sense of happiness and well-being.
          Developing technologies for Positive Safety has the potential to enhance workers&rsquo;
          well-being while contributing to both safety and productivity.
        </p>
        <p class="plenary-keywords">
          <strong>Keywords:</strong> positive safety, collaborative safety, foundational safety,
          creative safety, peace of mind, well-being
        </p>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Presentation

write("presentation.html", "Presentation Guidelines",
      f"How to prepare your oral or poster presentation for {CONF_TITLE}.",
hero("Presentation", "Presentation Guidelines",
     "What to prepare for your oral or poster presentation at INTEX Osaka.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - presentation guidelines
      Created 2026-11-08 at the Program Chair's request: a single page covering
      preparation for both oral and poster presentations, to sit beside the
      program. They will send the rest of the content as it is confirmed, so
      this page is deliberately a frame with the confirmed facts in it.

      CONFIRMED so far:
        - Oral: 15 minutes presentation, 5 minutes Q&A (Program Chair,
          2026-11-08).
        - Oral: the session rooms have a projector with an HDMI connection
          (Program Chair, 2026-11-09). The line about bringing an adapter is
          ours, not theirs - it follows from HDMI being the connection on
          offer, and is harmless if the venue turns out to supply adapters.
        - Poster: A0, one sheet, agreed with INTEX Osaka (General Chair,
          2026-10-03). Repeated here from poster.html at the Program Chair's
          request - if one changes, change both.
        - Poster boards are 900 mm wide (confirmed in the committee thread,
          2026-11-05). Portrait orientation follows from that: a landscape A0
          is 1189 mm wide and would not fit. That inference is ours, not a
          committee statement, so it is worded as a consequence of the board
          width rather than as a rule.

      NOT yet confirmed - do not invent: slide format and aspect ratio,
      whether a shared presentation computer is provided or presenters use
      their own laptop, when and where to load slides, poster mounting and
      removal times, and whether pins or tape are provided.
      ==========================================================================
    -->

    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>This page is being completed.</strong>
          <p>
            Presentation times and poster size are confirmed and shown below. The remaining
            practical details &mdash; equipment in the session rooms, slide formats, and poster
            mounting times &mdash; will be added here as the Program Committee confirms them.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Oral</span>
        <h2>Oral Presentations</h2>
        <p>
          Oral sessions run in parallel in Room 1, which is the Conference Hall, and Room 2, which is
          Rooms C and D. See the <a href="program.html">program at a glance</a> for the session
          structure.
        </p>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3>Your slot</h3>
          <p><strong>20 minutes</strong> in total.</p>
          <ul class="info-list">
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>15 minutes</strong> presentation</span></li>
            <li><span class="check" aria-hidden="true">&#10003;</span><span><strong>5 minutes</strong> questions and discussion</span></li>
          </ul>
        </article>

        <article class="card">
          <h3>In the session room</h3>
          <p>A projector with an <strong>HDMI connection</strong> is provided.</p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            If your laptop has no HDMI port, bring your own adapter.
          </p>
        </article>

        <article class="card">
          <h3>Still to be announced</h3>
          <p style="color: var(--muted); font-size: 15px;">
            The slide format to bring, whether a shared presentation computer is available, and
            when to load your presentation.
          </p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            These will be published on this page.
          </p>
        </article>

        <article class="card">
          <h3>Registration</h3>
          <p>
            At least one author of each accepted paper must
            <a href="registration.html">register</a> under a non-student category.
          </p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Poster</span>
        <h2>Poster Presentations</h2>
        <p>
          Two poster sessions are held in the Conference Hall, on December 2 and December 3.
          Presenters bring and mount their own poster and stand with it during the session.
        </p>
      </div>

      <div class="grid-3">
        <article class="card">
          <h3>Poster size</h3>
          <p><strong>A0, one sheet</strong> per contribution.</p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            841 &times; 1189 mm. Agreed with INTEX Osaka.
          </p>
        </article>

        <article class="card">
          <h3>Board width</h3>
          <p>The poster boards are <strong>900 mm wide</strong>.</p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            An A0 sheet in portrait orientation fits. Landscape A0 is 1189 mm wide and does not.
          </p>
        </article>

        <article class="card">
          <h3>Bring your own poster</h3>
          <p>The poster is not uploaded and not printed for you. Print it in advance and bring it
             with you.</p>
          <p style="color: var(--muted); font-size: 14px; margin-bottom: 0;">
            Mounting and removal times will be announced here.
          </p>
        </article>
      </div>

      <div class="notice-box info" style="margin-top: 24px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Submitting a poster is a separate step.</strong>
          <p>
            Abstracts go through IEEE RAS PaperPlaza. See
            <a href="poster.html">Poster Presentation</a> for the submission procedure and the
            deadline.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Questions</span>
        <h2>Who to Ask</h2>
      </div>
      <div class="prose">
        <p>
          Questions about presenting at the conference can be sent to
          <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. See also the
          <a href="contact.html">contact page</a>.
        </p>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Venue

write("venue.html", "Venue",
      f"Venue and access information for {CONF_TITLE} at {CONF_VENUE}.",
hero("Venue", "INTEX Osaka",
     f"{CONF_TITLE} will be held at INTEX Osaka, Osaka, Japan, {CONF_DATES}.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - venue location, 2026-11-26

      Added at the General Chair's request. Until now this page said only that
      "the specific halls and meeting rooms used by ... will be confirmed with
      the conference program", and that placeholder was never replaced, so the
      floor and the rooms appeared nowhere on the site.

      The General Chair supplied this sentence:

        "The conference venue is Zone B on the 2nd floor of Hall 5 at INTEX
         Osaka."

      It is NOT published in that wording, for one reason. INTEX Osaka uses
      "Hall 5 Zone B" for a GROUND-FLOOR exhibition hall of 1,625 sqm - see
      their own floor drawing hall_5ab_detail.pdf, titled "Exhibition Hall 5:
      Zone-A/B", which shows a single storey with Zone A and Zone B side by
      side. Nothing on the 2nd floor is called Zone B anywhere in INTEX's
      material. An attendee following venue signage for "Zone B" would end up
      downstairs in an empty exhibition hall.

      What IS confirmed, from INTEX Osaka's conference room page
      https://www.intex-osaka.com/en/organizer/hall/conference/ under the
      heading "Conference Rooms on the Center Building 2F and Hall 5 2F":

        Conference Rooms A & B          96 sqm,  48 people  -> Hall 5 2F
        International Conference Hall  414 sqm, 196-294 ppl -> Center Bldg 2F

      So the 2nd floor and Hall 5 in the General Chair's sentence are both
      right; only "Zone B" is the wrong label for it.

      Those two names match the room columns in our own program grid exactly
      (Room A, Room B, Conference Hall). The mapping below is the Website
      Chair's inference from that match and is PENDING CONFIRMATION by the
      General Chair.

      The walking route - West Gate, across the Gate Plaza to the Center
      Building, escalator up to 2F, reception at the top beside the
      International Conference Hall - is read off the access map the General
      Chair drew.

      "Party Hall" appears in the program grid but is not a room name INTEX
      Osaka publishes, so it is not described here.

      ACCESS MAP, added 2026-11-26. assets/img/accessmap.png was drawn by the
      General Chair over a crop of INTEX Osaka's own site plan. INTEX Osaka's
      site policy reserves that material - "unauthorized use or reproduction of
      those contents is prohibited", and it asks that Osaka IBPC be contacted
      before anything is reproduced. Permission was obtained before the map
      went up; the Website Chair was told so on 2026-11-26 and has not seen the
      permission itself. The credit under the figure names INTEX Osaka as the
      source of the base plan. If that permission is ever withdrawn, delete the
      "On arrival" section and the image file.

      The alpha channel of the PNG was fully opaque, so it was dropped and the
      file re-saved: same pixels, 788 KB down to 622 KB. No other change.

      ROOMS CORRECTED 2026-11-30. The paragraph above used to say that Room A
      and Room B in the program were INTEX's Conference Rooms A and B on Hall 5
      2F. That was the Website Chair's inference from the names matching, and
      it was wrong. The General Chair's final program, 4_Program261124
      (最終版2).xlsx, has no Room A or Room B at all: it has Room 1, which is
      the Conference Hall itself, and Room 2, which is Rooms C and D. Fixed to
      match, and the access map still shows the right floor either way.

      The same workbook heads its grid "All sessions and opening ceremony take
      place at B Zone (2F), Hall 5, INTEX Osaka", so the committee's own "B
      Zone" wording - which the General Chair first asked for on 2026-11-26 and
      which was held back then - is now used here. The caveat recorded in
      program.html still stands: INTEX Osaka themselves use "Hall 5 Zone B" for
      a GROUND-FLOOR exhibition hall, so venue signage may not agree with us.
      ==========================================================================
    -->

    <section class="section">
      <div class="two-column">
        <div>
          <div class="section-heading">
            <span class="kicker">Location</span>
            <h2>INTEX Osaka</h2>
          </div>
          <div class="prose">
            <p>
              INTEX Osaka is one of Japan's largest international exhibition and convention centres, located
              on Sakishima Island in Osaka Bay. It regularly hosts large international conferences and
              exhibitions.
            </p>
            <p>
              <strong>Address:</strong> 1-5-102 Nanko-kita, Suminoe-ku, Osaka 559-0034, Japan<br />
              <strong>Website:</strong>
              <a href="https://www.intex-osaka.com/en/" target="_blank" rel="noopener noreferrer">intex-osaka.com</a>
            </p>
            <p>
              <strong>{CONF_TITLE} is held in B Zone on the 2nd floor (2F) of Hall 5.</strong> Come in
              through the West Gate, cross the Gate Plaza to the Center Building, and take the escalator
              up to 2F. The registration desk is at the top of the escalator, beside the International
              Conference Hall.
            </p>
            <p>
              Every session room is on that one floor. <strong>Room 1</strong> in the program is the
              Conference Hall, where the opening ceremony, both plenary talks and both poster sessions
              are held; <strong>Room 2</strong> is Rooms C and D.
            </p>
            <p>
              <strong>The social events are not here.</strong> The welcome party, the conference lunch,
              the banquet and the award luncheon are all at the Grand Prince Hotel Osaka Bay. The
              <a href="program.html">program at a glance</a> names the room for each one.
            </p>
            <p>
              INTEX Osaka's own
              <a href="https://www.intex-osaka.com/en/facilities/" target="_blank" rel="noopener noreferrer">Facilities
              page</a> shows where each hall and conference room sits within the site.
            </p>
          </div>
        </div>

        <div>
          <img src="assets/img/Intex_Osaka.png" alt="INTEX Osaka convention centre"
               style="border-radius:var(--radius-lg);" />
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Getting there</span>
        <h2>Access</h2>
        <p>
          INTEX Osaka is served by three stations. Walking times below are from the venue operator; please
          confirm current timetables before travelling.
        </p>
      </div>

      <div class="grid-3">
        <article class="card">
          <h3>Nakafuto Station</h3>
          <p>
            Osaka Metro New Tram (Nanko Port Town Line). Approximately <strong>5 minutes on foot</strong> &mdash;
            the closest station to the venue.
          </p>
        </article>

        <article class="card">
          <h3>Trade Center-mae Station</h3>
          <p>
            Osaka Metro New Tram (Nanko Port Town Line). Approximately <strong>8 minutes on foot</strong>.
          </p>
        </article>

        <article class="card">
          <h3>Cosmosquare Station</h3>
          <p>
            Osaka Metro Chuo Line. Approximately <strong>9 minutes on foot</strong>, or transfer to the
            New Tram.
          </p>
        </article>
      </div>

      <div class="notice-box info" style="margin-top:22px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>INTEX Osaka advises Chuo Line passengers to use Cosmosquare rather than Nakafuto</strong>,
          as Nakafuto becomes very crowded during large events.
          <p>
            Indicative journey times: approximately 40 minutes from Osaka (Umeda) or Namba, 45 minutes from
            Shin-Osaka, and 50 minutes from Kobe (Sannomiya). See the
            <a href="https://www.intex-osaka.com/en/access/train/" target="_blank" rel="noopener noreferrer">official
            access page</a> for full routes, fares, and access by car, plane, or ferry.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">On arrival</span>
        <h2>Access Map</h2>
        <p>
          The red line runs from Nakafuto Station to the registration desk: in at the West Gate, across
          the Gate Plaza to the Center Building, then up the escalator to 2F. The inset shows that floor.
        </p>
      </div>

      <figure class="venue-map">
        <a href="assets/img/accessmap.png" target="_blank" rel="noopener noreferrer">
          <img src="assets/img/accessmap.png" width="1148" height="1288" loading="lazy"
               alt="Access map of INTEX Osaka. A red route leaves Nakafuto Station on the New Tram,
                    runs north past Hall 1, enters at the West Gate and crosses the Gate Plaza to the
                    Center Building, then climbs an escalator to the 2nd floor. An inset of the 2nd
                    floor shows the reception desk at the top of the escalator, beside the
                    International Conference Hall, with Conference Rooms A and B on Hall 5 2F and
                    Conference Rooms C, D and E further along." />
        </a>
        <figcaption>
          Open the map to see it full size. Base plan &copy; INTEX Osaka, reproduced with permission;
          the route and the labels were added by the organizers.
        </figcaption>
      </figure>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Airports</span>
        <h2>Arriving by Air</h2>
      </div>

      <div class="grid-2">
        <article class="card">
          <h3>Kansai International Airport (KIX)</h3>
          <p>
            The main international gateway to the Kansai region, connected to central Osaka by rail and
            limousine bus.
          </p>
        </article>

        <article class="card">
          <h3>Osaka International Airport (Itami, ITM)</h3>
          <p>
            Handles domestic flights, connected to central Osaka by limousine bus and the Osaka Monorail.
          </p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Osaka</span>
        <h2>About the City</h2>
      </div>
      <div class="two-column">
        <div class="prose">
          <p>
            Osaka is Japan's second-largest metropolitan area, known for its food culture, historic sites
            including Osaka Castle, and its role as a centre for manufacturing and robotics research.
          </p>
          <p>
            December in Osaka is cool and generally dry. Visitors should bring warm clothing and check the
            forecast before travelling.
          </p>
        </div>
        <div>
          <img src="assets/img/Osaka.png" alt="View of Osaka" style="border-radius:var(--radius-lg);" loading="lazy" />
        </div>
      </div>
    </section>

    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Visa support</strong>
          <p>
            Participants who require a visa to enter Japan should apply well in advance. Information on
            invitation letters for visa applications will be published with registration details.
          </p>
        </div>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Accommodation

write("accommodation.html", "Accommodation",
      f"Where to stay for {CONF_TITLE} at INTEX Osaka.",
hero("Accommodation", "Accommodation",
     "Where to stay for IEEE ISR/SIAS 2026 at INTEX Osaka.") +
f"""
  <main id="main">

    <!--
      ==========================================================================
      WEB CHAIR NOTE - accommodation, written 2026-10-28
      Deliberately short: attendees are mostly domestic and do not need to be
      told how to book a hotel in Osaka. The useful part is that INTEX sits on
      an artificial island, so the walk-to-venue option is worth naming.

      Only hotels verified against their own official sites are named.
      Do NOT re-add Sakishima Cosmo Tower Hotel: Osaka Prefecture published a
      closure notice for it, although INTEX Osaka's own accommodation page
      still listed it. That page was down for maintenance when this was
      written, so re-check it before adding anything from there.

      UPDATED 2026-11-30, at the General Chair's request. The Grand Prince
      Hotel Osaka Bay was already named here as a bayside option, but only as
      a place to sleep. The General Chair's final program,
      4_Program261124(最終版2).xlsx, puts the whole social programme there -
      welcome party, conference lunch, banquet, award luncheon AND the closing
      ceremony - so it is now the second venue of the conference, not a hotel
      suggestion, and the page says so before it says anything about booking.
      The closing ceremony being off-site matters for return travel, so it is
      named explicitly.

      Re-verified 2026-11-30 against the hotel's own site: the URL still
      resolves and the address is 1-13-11 Nanko-Kita, Suminoe-ku, Osaka
      559-0034.

      BOTH QUERIES ANSWERED by the Website Chair on 2026-11-30: the
      "3-minute walk" is correct and stands, and "No conference hotel block
      has been arranged" is still true even though the hotel now hosts the
      social programme. Neither needs re-checking.
      ==========================================================================
    -->
    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>No conference hotel block has been arranged.</strong>
          <p>
            Participants book their own accommodation. Early December is a busy travel period in
            Japan, so please book early. The areas below are the ones conference participants
            normally use; naming a hotel here is guidance, not an endorsement or a booking
            arrangement.
          </p>
        </div>
      </div>

      <div class="notice-box info" style="margin-top:18px;">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>The social programme is at the Grand Prince Hotel Osaka Bay, not at INTEX Osaka.</strong>
          <p>
            The welcome party on December 2, the conference lunch and the banquet on December 3, and the
            award luncheon and <strong>closing ceremony</strong> on December 4 are all held at the
            <a href="https://www.princehotels.com/osakabay/" target="_blank" rel="noopener noreferrer">Grand
            Prince Hotel Osaka Bay</a>, roughly a 3-minute walk from the conference venue. Worth knowing
            when you book a hotel, and worth knowing when you book your flight home: the conference ends
            there, not at INTEX Osaka. The <a href="program.html">program at a glance</a> gives the room
            and the time for each event.
          </p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Where to stay</span>
        <h2>Three Options</h2>
        <p>
          INTEX Osaka is on Sakishima, an artificial island in Osaka Bay, and so is the hotel hosting
          the social programme. Staying on the island means walking to both; staying in the city means
          about 40 minutes each way.
        </p>
      </div>

      <div class="grid-3">
        <article class="card">
          <h3>Bayside &mdash; walk to the venue</h3>
          <p>
            <a href="https://www.princehotels.com/osakabay/" target="_blank" rel="noopener noreferrer">Grand
            Prince Hotel Osaka Bay</a> is roughly a 3-minute walk from INTEX Osaka, and is where the
            welcome party, the banquet and the closing ceremony are held.
          </p>
          <p>
            Staying here puts you next to both venues. The island is quiet in the evening, though, with
            few places to eat outside the hotels.
          </p>
        </article>

        <article class="card">
          <h3>Bentencho &mdash; 3 stops away</h3>
          <p>
            On the Chuo Line, three stops from Cosmosquare with no transfer, and also on the JR Osaka
            Loop Line. A reasonable middle ground.
          </p>
          <p>
            <a href="https://iconia.co.jp/en-us/hotel-art-hotel-osaka-bay-tower-osaka" target="_blank" rel="noopener noreferrer">ART
            HOTEL Osaka Bay Tower</a> is next to Bentencho Station.
          </p>
        </article>

        <article class="card">
          <h3>City centre &mdash; most choice</h3>
          <p>
            Namba, Shinsaibashi and Umeda have by far the widest choice of hotels and restaurants,
            and the best onward connections to Kyoto, Kobe and Kansai Airport.
          </p>
          <p>
            About 40 minutes to the venue, changing to the Chuo Line at Hommachi.
          </p>
        </article>
      </div>

      <p style="color: var(--muted); font-size: 14px; margin-top: 18px;">
        See the <a href="venue.html">Venue</a> page for full access details and journey times.
      </p>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Committee

# Everything below is from the General Chair's 3_2_Committee_v3.docx, received
# 2026-11-13. It is the first full committee list we have had: before this the
# page carried six chairs and "to be announced" for the program committee.
#
# Four corrections of ours, nothing else changed:
#   - "IHI Corpration" -> "IHI Corporation" (the same file spells it correctly
#     under Award Chair).
#   - "Nippon Electric Control, Equipment Industries Association" -> no comma;
#     that is the association's name.
#   - "Nagaoka University of Technology,    Japan" -> single space.
#   - Thomas Bömer is the only Advisory Council member with no country; ",
#     Germany" added, as the same file gives for him under Associate Editors.
# The file heads a single name with "Publication Chairs"; published here as
# "Publication Chair" to agree with the one name listed.
#
# NOT published: the file's note "1名増えるかもしれません" (one more Advisory
# Council member may be added) is an internal remark, not website content.
#
# Yoji Yamada appears twice with different affiliations - Nagoya University on
# the Advisory Council, Tokai Innovation Institute as an Associate Editor.
# That is how the file has it; raised with the General Chair 2026-11-13.
#
# UPDATED 2026-11-30, from the General Chair. He reported affiliation changes
# for three Advisory Council members and gave the new wording, applied here
# verbatim except as noted:
#   - Hajime Asama: The University of Tokyo -> Waseda University. His line read
#     "Waseda University, Japan, Japan"; the duplicated country was dropped.
#   - Toshihiro Fujita: NECA -> SANKEN, The University of Osaka.
#   - Thomas Bömer: same institution, his wording - "DGUV IFA, Institute for
#     Occupational Safety and Health of the German Social Accident Insurance".
#     Previously "IFA - Institute ... (DGUV)". His Associate Editor line still
#     reads "DGUV / IFA, Germany", which is the same body abbreviated; the
#     General Chair named only the Advisory Council, so it was left alone.
# Added at the same request: Local Arrangement Co-Chairs Chihiro Nakagawa and
# Tetsuo Tsujioka, both Osaka Metropolitan University.
#
# NOT ACTED ON, raised with the General Chair 2026-11-30. The list he sent has
# seven Advisory Council members; ours has eight, and two lines differ from his
# beyond the three changes he named:
#   - Yoji Yamada (Nagoya University) is absent from his list. He wrote only of
#     affiliation changes, not of anyone leaving, so Yamada was kept. If the
#     Council really is down to seven, delete that line.
#   - Toshio Fukuda reads "Nagoya University, Japan" in his list and "Nagoya
#     University, Waseda University, Japan" here, from 3_2_Committee_v3.docx.
#     Kept as the committee file has it.

ADVISORY = [
    ("Toshio Fukuda",          "Nagoya University, Waseda University, Japan"),
    ("Tatsuo Arai",            "The University of Electro-Communications, Japan"),
    ("Hajime Asama",           "Waseda University, Japan"),
    ("Yoji Yamada",            "Nagoya University, Japan"),
    ("Toshihiro Fujita",       "SANKEN, The University of Osaka, Japan"),
    ("Jean-Christophe Blaise", "INRS, Institut National de Recherche et de Sécurité, France"),
    ("Damien Burlet-Vienney",  "IRSST, Institut de recherche Robert-Sauvé en santé et en sécurité du travail, Canada"),
    ("Thomas Bömer",           "DGUV IFA, Institute for Occupational Safety and Health of the German "
                               "Social Accident Insurance, Germany"),
]

COMMITTEE = [
    ("General Chair",           [("Tamio Tanikawa",      "AIST, Japan")]),
    ("General Co-Chair",        [("Akio Noda",           "Osaka Institute of Technology, Japan")]),
    ("Program Chair",           [("Kazutsugu Suita",     "Daido University, Japan")]),
    ("Program Co-Chair",        [("Kuniaki Kawabata",    "Japan Atomic Energy Agency, Japan")]),
    ("Publicity Chairs",        [("Keiko Ishii",         "Chuo University, Japan"),
                                 ("Shigemune Mitsugochi", "NECA, Japan"),
                                 ("Photchara Ratsamee",  "Kansai University, Japan")]),
    ("Publication Chair",       [("Yasushi Mae",         "Kansai University, Japan")]),
    ("Award Chair",             [("Hiroki Murakami",     "IHI Corporation, Japan")]),
    ("Finance Chair",           [("Kenichi Ohara",       "Meijo University, Japan")]),
    ("Local Arrangement Chair", [("Tomohito Takubo",     "Osaka Metropolitan University, Japan")]),
    ("Local Arrangement Co-Chairs", [("Chihiro Nakagawa",  "Osaka Metropolitan University, Japan"),
                                 ("Tetsuo Tsujioka",     "Osaka Metropolitan University, Japan")]),
]

ASSOCIATE_EDITORS = [
    ("Jean-Christophe Blaise",   "Institut National de Recherche et de Sécurité, France"),
    ("Damien Burlet-Vienney",    "IRSST &ndash; Institut de recherche Robert-Sauvé en santé et en sécurité du travail, Canada"),
    ("Thomas Bömer",             "DGUV / IFA, Germany"),
    ("Kuniaki Kawabata",         "Japan Atomic Energy Agency, Japan"),
    ("Bong Keun Kim",            "National Institute of Advanced Industrial Science and Technology (AIST), Japan"),
    ("Tetsuya Kimura",           "Nagaoka University of Technology, Japan"),
    ("Jyrki Matias Latokartano", "Tampere University, Finland"),
    ("Hideki Masago",            "Nagaoka University of Technology, Japan"),
    ("Takao Miyoshi",            "CYBERNET MBSE Co., Ltd., Japan"),
    ("Hiroki Murakami",          "IHI Corporation, Japan"),
    ("Yoshihiro Nakabo",         "National Institute of Advanced Industrial Science and Technology, Japan"),
    ("Keita Nakamura",           "Sapporo University, Japan"),
    ("Masayuki Okugawa",         "Aichi Institute of Technology, Japan"),
    ("Tsuyoshi Saito",           "National Institute of Occupational Safety and Health, Japan (JNIOSH), Japan"),
    ("Kengo Takahashi",          "Nagaoka University of Technology, Japan"),
    ("Tomohiro Umetani",         "Konan University, Japan"),
    ("Taichi Yamada",            "Japan Atomic Energy Agency, Japan"),
    ("Yoji Yamada",              "Tokai Innovation Institute, Japan"),
    ("Sho Yokota",               "Toyo University, Japan"),
    ("Jan Zimmermann",           "Institute for Occupational Safety and Health of the DGUV (IFA), Germany"),
]

def _people(people):
    return "\n".join(f"""          <div class="person">
            <div class="name">{name}</div>
            <div class="affil">{affil}</div>
          </div>""" for name, affil in people)

cards = "\n".join(f"""        <article class="card person-card">
          <div class="role">{role}</div>
{_people(people)}
        </article>""" for role, people in COMMITTEE)

def _name_list(people):
    items = "\n".join(f"""          <li>
            <div class="name">{name}</div>
            <div class="affil">{affil}</div>
          </li>""" for name, affil in people)
    return '        <ul class="name-list">\n%s\n        </ul>' % items

advisory_list = _name_list(ADVISORY)
editor_list   = _name_list(ASSOCIATE_EDITORS)

write("committee.html", "Committee",
      f"Organizing committee of {CONF_TITLE}.",
hero("Committee", "Organizing Committee",
     "The organizing committee of IEEE ISR/SIAS 2026.") +
f"""
  <main id="main">

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Organizing Committee</span>
        <h2>Conference Leadership</h2>
      </div>

      <div class="grid-3">
{cards}
      </div>
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Advisory</span>
        <h2>Advisory Council</h2>
      </div>
{advisory_list}
    </section>

    <section class="section">
      <div class="section-heading">
        <span class="kicker">Review</span>
        <h2>Program Committee</h2>
        <p>
          The Program Committee is chaired by <strong>Kazutsugu Suita</strong> (Daido University,
          Japan) with <strong>Kuniaki Kawabata</strong> (Japan Atomic Energy Agency, Japan) as
          Program Co-Chair.
        </p>
      </div>

      <h3>Associate Editors</h3>
{editor_list}
    </section>

    <section class="section">
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>Committee updates</strong>
          <p>
            Additional chairs and committee members will be added as appointments are confirmed. For
            corrections, please use the <a href="contact.html">Contact</a> page.
          </p>
        </div>
      </div>
    </section>

  </main>
""")

# ---------------------------------------------------------------- Contact

write("contact.html", "Contact",
      f"Contact information for {CONF_TITLE}.",
hero("Contact", "Contact Us",
     "How to reach the IEEE ISR/SIAS 2026 organizing committee.") +
f"""
  <main id="main">

    <section class="section">
      <!--
        WEB CHAIR NOTE: one address covers every kind of enquiry. If separate
        addresses are created later, this is the only block to change.
      -->
      <div class="notice-box info">
        <div class="notice-icon" aria-hidden="true">i</div>
        <div>
          <strong>All enquiries go to the conference mailing list.</strong>
          <p>
            Questions about the conference, registration, paper submission, the review process,
            or this website should all be sent to
            <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.
            Please state the subject of your enquiry. Messages are handled by the organizing committee.
          </p>
        </div>
      </div>
    </section>

  </main>
""")

print("done")
