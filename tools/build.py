#!/usr/bin/env python3
"""Generates every HTML page.

Edit the content below, then run:
    SITE_EMAIL=<address to show on the site> python3 tools/build.py
Without SITE_EMAIL the pages are built with a placeholder, for local preview only.
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://josephruelas.com"
CONTACT = os.environ.get("SITE_EMAIL", "you@example.com")
LINKEDIN = "https://www.linkedin.com/in/jrodriguezruelas"
GITHUB = "https://github.com/jorodgrz"
ORCID = "https://orcid.org/0009-0000-4068-2032"
DESCRIPTION = "Joseph Rodriguez, astrophysics student at UC San Diego researching merger-driven gamma-ray bursts."  # search results and link previews
TAGLINE = "Undergraduate Researcher in the Gravitational Wave Paleontology Lab<br>UC San Diego, B.S. June 2027"
AVAILABILITY = "Open to full-time work starting June 2027"
PAPER = "https://ucsdcloud-my.sharepoint.com/:b:/g/personal/jrodriguezruelas_ucsd_edu/IQCAUnEjuA96SbNLmKu8hiqSATThiH5inDEFWXiMMW6b6ho?e=W4PxYm"

ABOUT = [
    "Astrophysics 4th year at UC San Diego. I research the population of merger-driven gamma-ray bursts (GRB) to predict the rates, delay-time, and offset distributions across cosmic time using population synthesis (COMPAS), and compare them with LIGO-Virgo-KAGRA, gamma-ray burst, and kilonova observations.",
    f'Right now, I\'m focusing on getting my research published. I\'m also working towards the AWS Machine Learning Engineer certification and other smaller projects.',
]
SKILLS = {
    "Scientific Computing": ["Python (NumPy, SciPy, Pandas, Astropy)", "Git &amp; GitHub", "Data Visualization (Matplotlib, Seaborn)", "pytest"],
    "Machine Learning": ["PyTorch", "TensorFlow", "Scikit-learn", "XGBoost"],
    "Infrastructure &amp; Data": ["AWS (EC2, S3, SageMaker)", "PostgreSQL", "Docker", "Red Hat Linux", "CI/CD (GitHub Actions)"],
}
PROJECTS = [
    ("Hidden Mergers: Self-Supervised Learning on Gamma-Ray Bursts (in progress)",
     "Training a contrastive PyTorch encoder (SimCLR) on Swift/BAT light curves to rank 1,384 long bursts by similarity to known compact-object mergers. Evaluation tests, baselines, and controls were fixed before seeing results.",
     "View repo →", GITHUB + "/GRB-ML"),
    ("The Sea Shells of the Universe: Automating HI Shell Detection",
     "With Eric Chen (equal contribution), trained a U-Net to flag expanding gas shells in radio data: patch-level recall 0.97 and F1 0.88 on held-out galaxies. Also found that the standard shell types track how well a hole is resolved more than a clean physical split.",
     "View paper →", PAPER),
    ("SeaNN It Comin': Coastal Flood Prediction System",
     "A deep learning system for predicting coastal flooding events using GRU (Gated Recurrent Unit) neural networks and temporal feature engineering.",
     "View repo →", GITHUB + "/SeaNN-It-Comin"),
]
LAB = dict(
    org="Gravitational Wave Paleontology Lab", date="Feb 2026 - Present", repo=GITHUB + "/GRB", role="Undergraduate Researcher",
    summary="Predicting the rates, delay times, and host-galaxy offsets of merger-driven gamma-ray bursts with COMPAS population synthesis.",
    bullets=[
        "Built a Python pipeline that classifies simulated binary neutron star (BNS) and black hole-neutron star (BHNS) mergers by the gamma-ray burst they could produce, across 40 public COMPAS datasets (20 binary-evolution models for each population). The fiducial model alone has more than 1.3 million mergers.",
        "Applied physical selection cuts before classification, removing failed common-envelope ejections and neutron stars above the assumed maximum stable mass.",
        "Computed merger rates across cosmic time using IllustrisTNG star-formation and metallicity histories, and compared them with LIGO-Virgo-KAGRA rates and Swift short gamma-ray bursts.",
        "Modeled host-galaxy offsets by integrating binary orbits after supernova kicks, and compared them with observed short gamma-ray bursts using Anderson-Darling tests.",
        "Tested how results change with binary-evolution model, star-formation history, black hole spin, and class boundaries, and documented which conclusions depend on those assumptions.",
        "Wrote more than 600 automated tests, including checks against published values. Linting, type checks, and the unit and literature-value tests run in GitHub Actions.",
    ])
JOBS = [LAB, dict(
    org="General Atomics", date="Jun 2025 - Aug 2025", role="Infrastructure Engineering Intern",
    summary="Supported cloud and on-prem infrastructure operations while building automations and leading applied GenAI adoption.",
    bullets=[
        "Provisioned, configured, and decommissioned Windows/Linux VMs and AWS EC2 instances across a hybrid cloud and on-prem environments.",
        "Built Python and PowerShell tooling with AKIPS and IPAM APIs, cutting network and orphaned-server audit time by ~95%.",
        "Led the GA IT team’s GenAI adoption initiative and deployed a RAG onboarding agent on Azure for infrastructure workflows and ran an AI-augmentation panel and workshops for 200+ employees.",
    ]), dict(
    org="SPACES at UC San Diego", date="Jun 2024 - Jun 2025", role="Academic Success Program Coordinator",
    summary="Managed UC San Diego’s largest equity-focused textbook program and used data to improve access and purchasing decisions.",
    bullets=[
        "Served ~900 students annually while managing a $55K budget, inventory, logistics, and vendor coordination.",
        "Built Python analytics for application and demographic data, reducing processing time by 80%.",
        "Designed and analyzed a 100+ respondent survey on student cost burden and presented findings to the UC San Diego Academic Senate to inform access policy and funding.",
    ])]
CLUB = dict(
    org="Astronomy Club at UC San Diego", date="Sep 2024 - Present", site="https://astronomyclubatucsandiego-cloud.github.io/astrowebsite/", role="Vice President",
    summary="Helping run the student club for anyone at UC San Diego interested in astronomy and astrophysics.",
    bullets=[
        "Lead organizer of Hacking The Universe (April 2027), a hackathon on machine learning and AI in physics and astronomy.",
        "Created the club website with Astro and TypeScript, including a panel that calculates tonight's sunset, Moon, and planets for UC San Diego. It deploys automatically through GitHub Actions.",
    ])
RESEARCH = "I study merger-driven gamma-ray bursts with Prof. Floor Broekgaarden, using COMPAS population synthesis to predict BNS/BHNS merger rates, short-GRB class fractions, and host-galaxy offset distributions. My work combines large-scale simulation analysis, cosmic-integration modeling, and statistical comparison with LVK, GRB, and kilonova observations."
ALBUMS = {"photo-class": "Photography Class", "grad-26": "GRAD ’26", "grad-25": "GRAD ’25", "barcelona": "Barcelona", "tenerife": "Tenerife", "lake-tahoe": "Lake Tahoe"}
PHOTOS = json.loads((ROOT / "tools/photos.json").read_text())

COPY = '<button class="copy" type="button" aria-label="Copy to clipboard"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="9" y="4" width="11" height="13" rx="2"/><rect x="4" y="8" width="11" height="13" rx="2"/></svg></button>'
MAIL = f'<div class="email"><a href="mailto:{CONTACT}">{CONTACT}</a>{COPY}</div>'
SOCIAL = f'<div class="social"><a href="{LINKEDIN}" aria-label="LinkedIn"><i class="i-in"></i></a><a href="{GITHUB}" aria-label="GitHub"><i class="i-gh"></i></a><a href="{ORCID}" aria-label="ORCID"><i class="i-id"></i></a></div>'
DIVIDER = '<hr class="divider">'
# The Résumé link appears in the top navigation once assets/resume.pdf exists.
RESUME = '<a class="btn" href="/assets/resume.pdf">Résumé</a>' if (ROOT / "assets/resume.pdf").exists() else ""


def page(path, title, body, cls="", desc=DESCRIPTION):
    url = f"{SITE}/{path}"
    index = '<meta name="robots" content="noindex">' if path == "404.html" else f'<link rel="canonical" href="{url}">'
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{index}
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/icon.png">
<link rel="apple-touch-icon" href="/assets/img/icon.png">
<link rel="preload" href="/assets/fonts/geist-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script src="/assets/main.js" defer></script>
</head>
<body class="{cls}">
<header class="header">
<a class="logo" href="/"><img src="/assets/img/logo.webp" width="1672" height="608" alt="Joseph Rodriguez, home"></a>
<button class="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/></svg></button>
<nav class="nav" id="nav"><a class="btn" href="/research/">Research</a>{RESUME}<a class="btn" href="/photography/">Photography</a><a class="btn" href="/#contacts">Contact</a></nav>
</header>
{body}
<footer class="footer reveal">
<div><img class="wordmark" src="/assets/img/wordmark-name.webp" width="1807" height="252" alt="Joseph Rodriguez"><p>{AVAILABILITY}</p></div>
<div>{MAIL}{SOCIAL}</div>
</footer>
</body>
</html>
"""
    out = ROOT / (path if path.endswith(".html") else path + "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


def job(j, summary=None):
    repo = f'<a class="link" href="{j["repo"]}">View repo →</a>' if "repo" in j else ""
    if "site" in j:
        repo = f'<a class="link" href="{j["site"]}">View website →</a>'
    date = f'<p class="date">{j["date"]}</p>' if j["date"] else ""
    items = "".join(f"<li>{b}</li>" for b in j["bullets"])
    return (f'<article class="row job"><div class="side"><h3 class="label">{j["org"]}</h3>{date}{repo}</div>'
            f'<div><h4 class="sub">{j["role"]}</h4><p>{summary or j["summary"]}</p><ul>{items}</ul></div></article>')


def entry(j):
    """A job on the home page: everything in the right column, under the section label."""
    link = (f'<a class="link" href="{j["site"]}">View website →</a>' if "site" in j
            else f'<a class="link" href="{j["repo"]}">View repo →</a>' if "repo" in j else "")
    meta = " · ".join(x for x in (j["role"], j["date"]) if x)
    items = "".join(f"<li>{b}</li>" for b in j["bullets"])
    return (f'<article class="job"><h3 class="sub">{j["org"]}</h3><p class="meta">{meta}</p>'
            f'<p>{j["summary"]}</p><ul>{items}</ul>{link}</article>')


def img(p, sizes, alt, attrs='loading="lazy"'):
    u = f'/assets/photos/{p["name"]}'
    return (f'<img src="{u}-1600.webp" srcset="{u}-640.webp 640w, {u}-1600.webp 1600w" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{alt}" {attrs}>')


skills = "".join(f'<div><h3 class="sub">{k}</h3><ul class="chips">{"".join(f"<li>{s}</li>" for s in v)}</ul></div>' for k, v in SKILLS.items())
projects = "".join(f'<article><h3 class="sub">{t}</h3><p>{d}</p><a class="link" href="{u}">{l}</a></article>' for t, d, l, u in PROJECTS)
page("", "Joseph Rodriguez", f"""<main class="home">
<section class="hero"><h1><img class="wordmark" src="/assets/img/wordmark-name.webp" width="1807" height="252" alt="Joseph Rodriguez"></h1>
<img class="portrait" src="/assets/img/portrait.webp" width="256" height="256" alt="Portrait of Joseph Rodriguez">
<p>{TAGLINE}</p>{SOCIAL}</section>
<section class="row about reveal"><h2 class="label">About</h2><div>{"".join(f"<p>{p}</p>" for p in ABOUT)}</div></section>
{DIVIDER}
<section class="row reveal"><h2 class="label">Skills</h2><div class="skills">{skills}</div></section>
<section class="row projects reveal"><h2 class="label">Projects</h2><div>{projects}</div></section>
{DIVIDER}
<section class="row work reveal"><h2 class="label">Work history</h2><div>{"".join(map(entry, JOBS))}</div></section>
{DIVIDER}
<section class="row work reveal"><h2 class="label">Leadership</h2><div>{entry(CLUB)}</div></section>
{DIVIDER}
<section class="row contact reveal" id="contacts"><h2 class="label">Contact</h2><div class="facts">
<div><h3 class="sub">Location</h3><p>Los Angeles, California</p></div>
<div><h3 class="sub">Education</h3><p>UC San Diego, B.S. in Astrophysical Sciences, expected June 2027.</p></div>
<div><h3 class="sub">Email</h3>{MAIL}</div>
<div><h3 class="sub">Awards</h3><p>Hispanic Scholarship Fund Scholar</p></div>
</div></section>
{DIVIDER}
</main>""", "home")

page("research/", "Research — Joseph Rodriguez", f"""<main class="narrow">
<section class="intro"><h1 class="h1">Research</h1><p>{RESEARCH}</p><p>This page is in progress. More detail on the GRB work is coming.</p></section>
{DIVIDER}
<section class="position"><h2 class="h2">Current Position</h2>{job(LAB)}</section>
</main>""")

tiles = "".join(f'<a class="tile" href="/photography/{s}/">{img(PHOTOS[s][0], "(max-width:809px) 60vw, 600px", "", "")}<span>{t}</span></a>' for s, t in ALBUMS.items())
page("photography/", "Photography — Joseph Rodriguez", f"""<main class="narrow">
<section class="intro"><h1 class="h1 mid">Photography</h1><p>Based in Los Angeles, California</p></section>
{DIVIDER}
<section class="tiles">{tiles}</section>
</main>""")

for slug, title in ALBUMS.items():
    cover, *rest = PHOTOS[slug]
    # Column widths that make both columns end at the same height (792px of photos, 16px gaps)
    (r0, g0), (r1, g1) = [(sum(p["h"] / p["w"] for p in rest if p["col"] == c), 16 * (sum(p["col"] == c for p in rest) - 1)) for c in (0, 1)]
    left = (792 * r1 + g1 - g0) / (r0 + r1) / 792
    cols = "".join(
        "<div>" + "".join(img(p, "(max-width:809px) 50vw, 396px", p.get("alt") or f"{title} photo {int(p['name'][-2:]) + 1}") for p in rest if p["col"] == c) + "</div>"
        for c in (0, 1))
    page(f"photography/{slug}/", f"{title} — Photography", f"""<main class="narrow">
<a class="back" href="/photography/">← Photography</a><h1 class="h1">{title}</h1>
{img(cover, "(max-width:809px) 100vw, 808px", cover.get("alt") or f"{title} cover photo", 'class="cover"')}
<section class="columns" style="grid-template-columns:{left:.4f}fr {1 - left:.4f}fr">{cols}</section>
</main>""", "album", f"{title}, photographed by Joseph Rodriguez")

page("404.html", "Page not found — Joseph Rodriguez", """<main class="missing"><h1 class="h2">This page doesn't exist.</h1><p>You might have followed a broken link or mistyped the address. Either way, there's nothing here.</p><a class="btn" href="/">Back to home</a></main>""", "notfound")

urls = ["", "research/", "photography/"] + [f"photography/{s}/" for s in ALBUMS]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("Built", len(urls) + 1, "pages")
if "SITE_EMAIL" not in os.environ:
    print("WARNING: SITE_EMAIL is not set, so the pages show a placeholder address. Do not publish this build.")
