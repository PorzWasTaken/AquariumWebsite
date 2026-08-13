#!/usr/bin/env python3
"""
Static site builder for the Bangsaen Aquarium Guide.

Standard-library only (no pip dependencies). Reads:
  - templates/layout.html   the shared page shell (header/nav/footer)
  - content/*.html          hand-written body content for static pages
  - data/species.json       structured species data (single source of truth)

...and writes fully-rendered static HTML files to the repo root and
species/ directory, ready to serve with any static file server or
GitHub Pages. Re-run this script after editing data/species.json or any
content/template file:

    python3 scripts/build.py

This keeps species markup from being hand-duplicated: add or edit an
entry in data/species.json and rebuild to regenerate its page and its
card in the species directory.
"""

import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
CONTENT = ROOT / "content"
DATA = ROOT / "data"
SITE_NAME = "Bangsaen Aquarium Guide"

# Root-relative hrefs used in nav/footer links, keyed by page id.
NAV_TARGETS = {
    "home": "index.html",
    "species": "species/index.html",
    "about": "about.html",
    "conservation": "conservation.html",
    "contact": "contact.html",
}


def read(path):
    return path.read_text(encoding="utf-8")


def render_layout(layout_tpl, *, title, description, content, prefix, active, canonical):
    """Fill in the shared layout template for one page.

    prefix: "" for root-level pages, "../" for pages inside species/.
    active: which nav id (from NAV_TARGETS) should get aria-current="page".
    """
    out = layout_tpl
    out = out.replace("{{TITLE}}", html.escape(title))
    out = out.replace("{{DESCRIPTION}}", html.escape(description))
    out = out.replace("{{CANONICAL}}", html.escape(canonical))
    out = out.replace("{{PREFIX}}", prefix)
    out = out.replace("{{CONTENT}}", content)
    out = out.replace("{{ABOUT_HREF}}", prefix + NAV_TARGETS["about"])

    species_href = NAV_TARGETS["species"] if prefix == "" else "index.html"
    out = out.replace("{{SPECIES_HREF}}", species_href)

    for nav_id in NAV_TARGETS:
        marker = "{{NAV_%s}}" % nav_id.upper()
        current = 'aria-current="page"' if nav_id == active else ""
        out = out.replace(marker, current)

    return out


def render_static_page(layout_tpl, *, page_id, title, description, fragment_name, canonical_path):
    fragment = read(CONTENT / fragment_name)
    return render_layout(
        layout_tpl,
        title=title,
        description=description,
        content=fragment,
        prefix="",
        active=page_id,
        canonical="https://example.org/" + canonical_path,
    )


def render_list_block(items, css_class):
    lis = "\n".join("      <li>{}</li>".format(html.escape(item)) for item in items)
    return '    <ul class="{}">\n{}\n    </ul>'.format(css_class, lis)


def render_species_card(species):
    search_terms = " ".join(
        [
            species["common_name"],
            species["scientific_name"],
            species.get("family", ""),
        ]
    ).lower()
    return """      <div class="card" data-species-card data-search="{search}">
        <div class="card-photo">
          <img src="{image}" alt="{alt}" loading="lazy" decoding="async" width="640" height="400">
        </div>
        <div class="card-body">
          <h3>{name}</h3>
          <p class="scientific-name">{scientific}</p>
          <p>{teaser}</p>
          <a class="btn btn-primary" href="{slug}.html">View details</a>
        </div>
      </div>""".format(
        search=html.escape(search_terms),
        image=html.escape("../" + species["image"]),
        alt=html.escape(species["image_alt"]),
        name=html.escape(species["common_name"]),
        scientific=html.escape(species["scientific_name"]),
        teaser=html.escape(species["appearance"]),
        slug=species["slug"],
    )


def render_species_index(layout_tpl, species_list):
    intro = read(CONTENT / "species_index_intro.html")
    cards = "\n".join(render_species_card(s) for s in species_list)
    content = intro.replace("{{SPECIES_CARDS}}", cards)
    return render_layout(
        layout_tpl,
        title="Species Directory — " + SITE_NAME,
        description=(
            "Browse fish, seahorses, sharks, rays, and reef species associated with "
            "the Gulf of Thailand and the Bangsaen Aquarium's exhibits."
        ),
        content=content,
        prefix="../",
        active="species",
        canonical="https://example.org/species/index.html",
    )


def render_species_detail(layout_tpl, species):
    behavior_html = render_list_block(species["behavior"], "behavior-list")
    facts_html = render_list_block(species["facts"], "fact-list")

    content = """<section class="section">
  <div class="container">
    <p class="breadcrumb"><a href="index.html">Species Directory</a> / {name}</p>
    <div class="species-hero">
      <div>
        <div class="species-photo">
          <img src="../{image}" alt="{alt}" loading="lazy" decoding="async" width="900" height="700">
        </div>
        <p class="photo-caption">Photo: {credit}.</p>
      </div>
      <div>
        <h1>{name}</h1>
        <p class="scientific-name" style="font-size:1.1rem;">{scientific}</p>
        <span class="status-badge">{status}</span>
        <ul class="species-meta-list">
          <li><strong>Family</strong> {family}</li>
          <li><strong>Appearance</strong> {appearance}</li>
          <li><strong>Habitat</strong> {habitat}</li>
          <li><strong>Diet</strong> {diet}</li>
        </ul>
      </div>
    </div>

    <div class="detail-block">
      <h2>Behavior</h2>
{behavior}
    </div>

    <div class="detail-block">
      <h2>Interesting facts</h2>
{facts}
    </div>

    <div class="exhibit-note">
      <strong>About this entry:</strong> {exhibit_note} Content is researched
      for general biological accuracy; it is not an official statement of
      the aquarium's current exhibit roster. See the
      <a href="../about.html">About page</a> for more on how species were
      selected for this site.
    </div>
  </div>
</section>""".format(
        name=html.escape(species["common_name"]),
        scientific=html.escape(species["scientific_name"]),
        status=html.escape(species["conservation_status"]),
        family=html.escape(species.get("family", "—")),
        appearance=html.escape(species["appearance"]),
        habitat=html.escape(species["habitat"]),
        diet=html.escape(species["diet"]),
        behavior=behavior_html,
        facts=facts_html,
        image=html.escape(species["image"]),
        alt=html.escape(species["image_alt"]),
        credit=html.escape(species["image_credit"]),
        exhibit_note=html.escape(species["exhibit_note"]),
    )

    return render_layout(
        layout_tpl,
        title="{} ({}) — {}".format(species["common_name"], species["scientific_name"], SITE_NAME),
        description="Appearance, habitat, diet, behavior, and facts about the {}.".format(
            species["common_name"]
        ),
        content=content,
        prefix="../",
        active="species",
        canonical="https://example.org/species/{}.html".format(species["slug"]),
    )


def main():
    layout_tpl = read(TEMPLATES / "layout.html")
    species_list = json.loads(read(DATA / "species.json"))

    pages = [
        dict(
            page_id="home",
            title=SITE_NAME + " — Fish, Facts & Marine Life at Bangsaen",
            description=(
                "An informational guide to the public aquarium at the Institute of "
                "Marine Science, Burapha University, Bangsaen, Chonburi, Thailand: "
                "species, behavior, facts, conservation, and visitor info."
            ),
            fragment_name="home.html",
            canonical_path="index.html",
            out_path=ROOT / "index.html",
        ),
        dict(
            page_id="about",
            title="About & Visitor Info — " + SITE_NAME,
            description="What the Bangsaen Aquarium is, its location, and visitor details to verify before you go.",
            fragment_name="about.html",
            canonical_path="about.html",
            out_path=ROOT / "about.html",
        ),
        dict(
            page_id="conservation",
            title="Conservation & Education — " + SITE_NAME,
            description="Marine conservation issues facing the Gulf of Thailand and how visitors can help.",
            fragment_name="conservation.html",
            canonical_path="conservation.html",
            out_path=ROOT / "conservation.html",
        ),
        dict(
            page_id="contact",
            title="Contact & Location — " + SITE_NAME,
            description="How to find the Institute of Marine Science / Bangsaen Aquarium and reach it directly.",
            fragment_name="contact.html",
            canonical_path="contact.html",
            out_path=ROOT / "contact.html",
        ),
    ]

    for page in pages:
        rendered = render_static_page(
            layout_tpl,
            page_id=page["page_id"],
            title=page["title"],
            description=page["description"],
            fragment_name=page["fragment_name"],
            canonical_path=page["canonical_path"],
        )
        page["out_path"].write_text(rendered, encoding="utf-8")
        print("wrote", page["out_path"].relative_to(ROOT))

    species_dir = ROOT / "species"
    species_dir.mkdir(exist_ok=True)

    index_html = render_species_index(layout_tpl, species_list)
    (species_dir / "index.html").write_text(index_html, encoding="utf-8")
    print("wrote species/index.html")

    for species in species_list:
        detail_html = render_species_detail(layout_tpl, species)
        out_path = species_dir / "{}.html".format(species["slug"])
        out_path.write_text(detail_html, encoding="utf-8")
        print("wrote species/{}.html".format(species["slug"]))


if __name__ == "__main__":
    main()
