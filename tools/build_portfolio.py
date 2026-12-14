#!/usr/bin/env python3
"""Build the static portfolio from projects.json. Python standard library only."""

import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def escape(value):
    return html.escape(str(value), quote=True)


def validate_url(value):
    parsed = urlsplit(value)
    if parsed.scheme not in ("", "https") or value.startswith("//"):
        raise ValueError(f"Project URLs must be root-relative or HTTPS: {value!r}")
    if not parsed.scheme and not value.startswith("/"):
        raise ValueError(f"Local project URL must start with /: {value!r}")
    return value


def render_project(project, index):
    title = escape(project["title"])
    pid = escape(project["id"])
    category = escape(project["category"])
    description = escape(project["description"])
    url = escape(validate_url(project["url"]))
    action = escape(project.get("action", "Open project"))
    external = project["url"].startswith("https://")
    external_attrs = ' target="_blank" rel="noopener noreferrer"' if external else ""
    external_label = '<span class="sr-only"> (opens in a new tab)</span>' if external else ""
    search = escape(" ".join([
        project["title"], project["category"], project["description"],
        project.get("format", ""), project.get("note", ""), *project.get("keywords", []),
    ]))
    featured = bool(project.get("featured"))
    classes = "project-card featured" if featured else "project-card"
    category_text = f"Featured / {category}" if featured else category
    format_text = escape(project.get("format", ""))
    top = f'''<div class="project-topline">
              <div class="project-category"><span class="mono">{category_text}</span><span class="project-format">{format_text}</span></div>
              <span class="project-index" aria-hidden="true">{index:02d}</span>
            </div>'''
    note = f'<p class="project-note">{escape(project["note"])}</p>' if project.get("note") else ""
    copy = f'''{top}
            <h3 id="title-{pid}">{title}{external_label}</h3>
            <p id="description-{pid}" class="project-description">{description}</p>
            {note}
            <span class="project-action">{action}<span class="action-arrow" aria-hidden="true">↗</span></span>'''
    if featured:
        portraits = project.get("portraits", [])
        if len(portraits) != 2:
            raise ValueError("The featured project requires two named portraits")
        figures = []
        for person in portraits:
            src = escape(validate_url(person["src"]))
            name = escape(person["name"])
            figures.append(f'''<figure class="portrait">
                <div class="portrait-print"><img src="{src}" alt="" width="512" height="512" loading="lazy" decoding="async"></div>
                <figcaption>{name}</figcaption>
              </figure>''')
        copy = f'''<div class="featured-copy">{copy}</div>
          <div class="featured-visual" aria-label="Portraits of {escape(portraits[0]['name'])} and {escape(portraits[1]['name'])}">
            <div class="visual-heading"><span class="mono">Two minds.</span><span class="mono">One argument.</span></div>
            <div class="portrait-pair">{"".join(figures)}</div>
          </div>'''
    return f'''<article class="{classes}" data-category="{category}" data-search="{search}">
          <a class="project-link" href="{url}" aria-labelledby="title-{pid}" aria-describedby="description-{pid}"{external_attrs}>
            {copy}
          </a>
        </article>'''


def build():
    data = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    projects = data["projects"]
    if not projects:
        raise ValueError("The portfolio must contain at least one project")
    ids = [project["id"] for project in projects]
    if len(ids) != len(set(ids)):
        raise ValueError("Project IDs must be unique")
    if sum(bool(project.get("featured")) for project in projects) > 1:
        raise ValueError("Choose at most one featured project")
    projects = sorted(projects, key=lambda project: not project.get("featured", False))
    categories = list(dict.fromkeys(project["category"] for project in projects))
    preferred_order = ["Tools", "Research", "Writing", "Experiments"]
    categories.sort(key=lambda name: (preferred_order.index(name) if name in preferred_order else len(preferred_order), name))
    filters = ['<button class="filter" type="button" data-filter="all" aria-pressed="true" aria-controls="project-grid">All work</button>']
    for category in categories:
        filters.append(f'<button class="filter" type="button" data-filter="{escape(category)}" aria-pressed="false" aria-controls="project-grid">{escape(category)}</button>')
    cards = "\n        ".join(render_project(project, index) for index, project in enumerate(projects, start=1))
    count_label = f"{len(projects)} {'project' if len(projects) == 1 else 'projects'}"
    output = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#2630c4">
  <title>Milo Chao — Projects, ideas &amp; experiments</title>
  <meta name="description" content="The portfolio of Milo Chao. Tools, stories, and experiments about people, brands, and culture.">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Milo Chao — Curiosity, put to work.">
  <meta property="og:description" content="Tools, stories, and experiments about people, brands, and culture.">
  <meta property="og:url" content="https://milochao.com/">
  <link rel="canonical" href="https://milochao.com/">
  <link rel="preload" href="/portfolio-assets/fonts/schibsted-grotesk-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/portfolio-assets/fonts/courier-prime-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/portfolio-assets/portfolio.css">
  <script defer src="/portfolio-assets/portfolio.js"></script>
</head>
<body id="top">
  <a class="skip-link" href="#work">Skip to the projects</a>
  <div class="shell">
    <header class="site-header">
      <a class="identity" href="/" aria-label="Milo Chao home">Milo Chao.</a>
      <nav class="site-nav" aria-label="Main navigation">
        <a href="#work">Work</a>
        <a href="#about">About</a>
        <a class="source-nav" href="https://github.com/milochao" target="_blank" rel="noopener noreferrer">GitHub<span class="external-arrow" aria-hidden="true">↗</span><span class="sr-only"> (opens in a new tab)</span></a>
      </nav>
    </header>
    <main>
      <section class="intro" aria-labelledby="intro-title">
        <div class="intro-topline">
          <p class="mono">Strategy / Culture / Experiments</p>
          <p class="mono intro-location">Independent. New York.</p>
        </div>
        <h1 id="intro-title">Curiosity,<span>put to work.</span></h1>
        <div class="intro-bottom">
          <a class="intro-note" href="#work"><span class="down-arrow" aria-hidden="true">↘</span><p>A collection of questions<br>made into things.</p></a>
          <p class="intro-copy">I’m Milo Chao, a strategist building tools, stories, and experiments about people, brands, and culture.</p>
        </div>
      </section>
      <section class="work" id="work" aria-labelledby="work-title">
        <div class="section-heading">
          <div class="section-title"><span class="section-number" aria-hidden="true">(01)</span><h2 id="work-title">Selected work</h2></div>
          <p class="project-count mono" id="project-count">{count_label}</p>
        </div>
        <div class="catalogue-controls" id="catalogue-controls" hidden>
          <fieldset class="project-filters"><legend class="sr-only">Filter projects by type</legend>{"".join(filters)}</fieldset>
          <label class="project-search" for="project-search">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"></circle><path d="m15.5 15.5 5 5"></path></svg>
            <span class="sr-only">Search projects</span><input id="project-search" type="search" placeholder="Search the collection" autocomplete="off" aria-controls="project-grid">
          </label>
        </div>
        <p class="sr-only" id="search-status" role="status" aria-live="polite" aria-atomic="true"></p>
        <div class="project-grid" id="project-grid">
        {cards}
        </div>
        <div class="empty-state" id="empty-state" hidden>
          <h3>No projects found.</h3>
          <p>Try a different word or reset the filters to see the whole collection.</p>
          <button class="reset-search" id="reset-search" type="button">Show all projects</button>
        </div>
        <p class="catalogue-note">A growing collection. Some projects ask a question. Some help you answer one.</p>
      </section>
    </main>
  </div>
  <section class="about-wrap" id="about" aria-labelledby="about-title">
    <div class="about shell">
      <div class="about-heading"><span class="section-number" aria-hidden="true">(02)</span><span class="mono">About Milo</span></div>
      <div class="about-grid">
        <h2 id="about-title">A strategist<br>who makes things.</h2>
        <div class="about-copy">
          <p>My work starts with people: what they believe, what they do, and the gap between the two.</p>
          <p>I turn those questions into brand strategy, research, writing, and tools you can use. This is where that work lives.</p>
          <div class="about-links"><a href="#work">Explore the work <span aria-hidden="true">↑</span></a><a href="https://github.com/milochao" target="_blank" rel="noopener noreferrer">Find me on GitHub <span aria-hidden="true">↗</span><span class="sr-only"> (opens in a new tab)</span></a></div>
        </div>
      </div>
    </div>
  </section>
  <footer class="site-footer shell">
    <p>© 2026 Milo Chao · 100% Human L.L.C.</p>
    <a href="#top">Back to top <span aria-hidden="true">↑</span></a>
  </footer>
</body>
</html>
'''
    (ROOT / "index.html").write_text("\n".join(line.rstrip() for line in output.splitlines()) + "\n", encoding="utf-8")
    print(f"Built index.html: {len(projects)} projects, {len(categories)} categories.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    build()
