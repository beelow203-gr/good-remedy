"""Build the acquisition pages beneath the corporate site from tools/acquisition_content.json.

Static output, same design as the service pages (assets/operations.css, site.js). Run from the
repository root:  python3 tools/build_acquisition.py
Writes: /business-services/ (hub, 9 services, retired-slug redirects), /business-services/guides/
(hub, 8 buyer guides, retired-guide redirects), /guides/ (hub, 6 AI implementation guides).
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C = json.loads((ROOT / "tools" / "acquisition_content.json").read_text())
REVIEWED = "December 2026"
SITE = "https://grmove.com"
e = html.escape

# Credible bounded services: slug -> (short name, group, card line). Order is the hub order.
SERVICES = {
    "b2b-appointment-setting": ("B2B appointment setting", "Win and grow",
        "Researched, individually reviewed outbound email that books qualified meetings with your team."),
    "rfp-bid-response": ("RFP and bid response", "Win and grow",
        "A prepared response mapped to every requirement, with open items listed before you decide to submit."),
    "contract-abstraction": ("Contract abstraction", "Documents and records",
        "Key terms out of the PDFs and into a structured register, each tied to its source."),
    "lease-abstraction-critical-dates": ("Lease abstraction and critical dates", "Documents and records",
        "A reconciled abstract and a critical-date register that operators can act from."),
    "sop-process-documentation": ("SOP and process documentation", "Documents and records",
        "Procedures someone else can run, with the decisions and exceptions written down."),
    "crm-cleanup": ("CRM cleanup", "Data cleanup",
        "Duplicates, stale records and ownership conflicts resolved under rules you approve."),
    "vendor-master-cleanup": ("Vendor master cleanup", "Data cleanup",
        "A reconciled vendor file with every merge and deactivation visible before it is applied."),
    "data-migration-cleanup": ("Data migration and reconciliation", "Data cleanup",
        "Mapped, tested and reconciled records, so the migration is checked, not assumed."),
    "ecommerce-catalog-management": ("Ecommerce catalog cleanup", "Data cleanup",
        "A consistent catalog built from your approved product data, with a change log."),
}
SERVICE_NOTES = {
    "b2b-appointment-setting": "Good Remedy runs this outbound process for its own business development.",
}
# Recurring queue work carried only as a managed operation (pilot), not sold as a standalone service.
OPERATIONS = [
    ("Accounts receivable follow-up", "ar-follow-up-desk", "outsourced-accounts-receivable-follow-up"),
    ("Renewal follow-up", "saas-renewal-desk", None),
    ("Supplier onboarding", "supplier-onboarding", "supplier-onboarding-outsourcing"),
    ("Order entry and order management", "order-management-desk", "outsourced-order-management"),
    ("Subcontractor certificate tracking", "subcontractor-coi-compliance", None),
    ("Invoice intake and exception routing", "ap-processing", None),
]
# Retired, not offered: regulated, contingency, or outside Good Remedy's direction. Redirect only.
RETIRED = ["ap-recovery-audit", "business-license-renewals", "cam-lease-overcharge-recovery", "denial-appeal-management",
           "freight-invoice-recovery", "manufacturer-warranty-recovery", "marketplace-management", "permit-expediting",
           "prior-authorization-administration", "provider-enrollment", "retail-deduction-recovery", "start", "started"]
RETIRED_GUIDES = ["accounts-payable-recovery-audit", "permit-expediting-what-to-outsource",
                  "provider-enrollment-cost-and-process", "warranty-claim-recovery-outsourcing"]
GUIDE_FOR_SERVICE = {"rfp-bid-response": "outsource-rfp-response", "lease-abstraction-critical-dates": "lease-abstraction-cost-and-scope",
                     "sop-process-documentation": "sop-documentation-service", "crm-cleanup": "crm-cleanup-before-migration",
                     "data-migration-cleanup": "crm-cleanup-before-migration", "ecommerce-catalog-management": "ecommerce-catalog-cleanup"}

TEMPLATE = (ROOT / "ai-work-review" / "index.html").read_text()
HEADER = TEMPLATE[TEMPLATE.index("<body>"):TEMPLATE.index("<main id=\"main\">")]
FOOTER = TEMPLATE[TEMPLATE.index("</main>") + len("</main>"):]
ORG = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Good Remedy", "url": f"{SITE}/",
       "email": "hello@grmove.com", "telephone": "+19175545582"}


def head(title, description, path, ld):
    url = SITE + path
    graph = {"@context": "https://schema.org", "@graph": [ORG, *ld]}
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="theme-color" content="#071720">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Good Remedy">
  <meta property="og:locale" content="en_US">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:image" content="{SITE}/assets/og-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Good Remedy">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(description)}">
  <meta name="twitter:image" content="{SITE}/assets/og-card.png">
  <link rel="icon" href="/assets/favicon-64.png" type="image/png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <script>document.documentElement.classList.add("js")</script>
  <link rel="stylesheet" href="/assets/operations.css">
  <script type="application/ld+json">{json.dumps(graph, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
"""


def page(path, title, description, ld, main):
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, description, path, ld) + HEADER + '<main id="main">\n' + main + "\n</main>" + FOOTER)
    return path


def redirect(path, target):
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={target}">'
                   f'<link rel="canonical" href="{SITE}{target}"><meta name="robots" content="noindex,follow"><title>Good Remedy</title>'
                   f"<script>location.replace('{target}');</script></head><body><p><a href=\"{target}\">Go to Good Remedy</a></p></body></html>\n")


def blocks(items):
    parts = []
    for b in items:
        if "p" in b:
            parts.append(f"<p>{e(b['p'])}</p>")
        elif "ul" in b:
            parts.append('<ul class="plain-list">' + "".join(f"<li>{e(x)}</li>" for x in b["ul"]) + "</ul>")
    faqs = [b for b in items if "q" in b]
    if faqs:
        parts.append('<div class="faq-list">' + "".join(
            f"<details><summary>{e(b['q'])}</summary><p>{e(b['a'])}</p></details>" for b in faqs) + "</div>")
    return "".join(parts)


def hero(crumbs, eyebrow, h1, lede, actions):
    crumb = '<a href="/">Good Remedy</a>' + "".join(
        f"<span>/</span>" + (f'<a href="{href}">{e(name)}</a>' if href else f"<span>{e(name)}</span>") for name, href in crumbs)
    return f"""<section class="service-hero">
  <div class="shell">
    <div class="breadcrumb">{crumb}</div>
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{e(h1)}</h1>
    <p class="service-lede">{e(lede)}</p>
    <div class="hero-actions">{actions}</div>
  </div>
</section>"""


def ask(name, label="Ask about this service", source="/business-services/"):
    from urllib.parse import quote
    return (f'<a class="button button-primary" href="/?interest=service&amp;work={quote(name)}&amp;from={quote(source)}#contact">'
            f'{e(label)}</a>')


def footer_cta(eyebrow, h2, p, action):
    return f"""<section class="service-footer-cta">
  <div class="shell"><p class="eyebrow">{e(eyebrow)}</p><h2>{e(h2)}</h2><p>{e(p)}</p>{action}</div>
</section>"""


def service_page(slug):
    s = C["services"][slug]
    name, group, line = SERVICES[slug]
    sections = "".join(
        f'<section class="content-block"><p class="eyebrow dark-eyebrow">{e(sec["heading"])}</p>{blocks(sec["blocks"])}</section>'
        for sec in s["sections"])
    note = SERVICE_NOTES.get(slug)
    guide = GUIDE_FOR_SERVICE.get(slug)
    related = [o for o in SERVICES if SERVICES[o][1] == group and o != slug]
    aside = (f'<aside class="service-aside"><h2>How it starts</h2><p>Send a sample of the actual work. We confirm the scope, '
             f'the result, the boundary and the price in writing before anything begins.</p>'
             + (f"<p>{e(note)}</p>" if note else "")
             + '<p>Every engagement runs on the same discipline as Good Remedy\'s AI operations work: your records, named '
               'decision owners, and a result you can inspect.</p>'
             + "<h2>Related</h2><p>" + "<br>".join(f'<a href="/business-services/{o}/">{e(SERVICES[o][0])}</a>' for o in related)
             + (f'<br><a href="/business-services/guides/{guide}/">Guide: {e(C["service_guides"][guide]["h1"])}</a>' if guide else "")
             + "".join(f'<br><a href="/business-services/guides/{k}/">Free tool: {e(t["title"])}</a>'
                       for k, t in C.get("tools", {}).items() if t["service"] == slug)
             + "".join(f'<br><a href="/business-services/guides/{k}/">Example: {e(x["title"])}</a>'
                       for k, x in C.get("examples", {}).items() if x["service"] == slug)
             + '<br><a href="/business-services/">All business services</a></p></aside>')
    main = (hero([("Business services", "/business-services/"), (name, None)], f"Business service · {group}", s["h1"],
                 s["answer"], ask(name, source=f"/business-services/{slug}/") + '<a class="button button-quiet" href="/business-services/">All business services</a>')
            + f'\n<section class="section section-white">\n  <div class="shell service-layout">\n    {aside}\n    <div>{sections}</div>\n  </div>\n</section>\n'
            + footer_cta("Business service", "Start with the actual work.",
                         "Send the backlog, document set, queue or current process. We will confirm whether the scope fits before anything moves.",
                         ask(name, "Ask about this service", f"/business-services/{slug}/")))
    ld = [{"@type": "Service", "name": s["h1"], "serviceType": name, "description": s["answer"],
           "provider": {"@id": f"{SITE}/#organization"}, "areaServed": "US", "url": f"{SITE}/business-services/{slug}/"}]
    desc = s["meta_description"] or s["answer"]
    return page(f"/business-services/{slug}/", f"{s['h1']} | Good Remedy", desc, ld, main)


def article_page(path, data, crumbs, kind):
    sections = "".join(
        f'<section class="content-block"><h2>{e(sec["heading"])}</h2>{blocks(sec["blocks"])}</section>' for sec in data["sections"])
    main = (hero(crumbs, data["eyebrow"], data["h1"], data["answer"],
                 f'<a class="button button-primary" href="/?from={path}#contact">Start a conversation</a>')
            + f'\n<section class="section section-white">\n  <div class="shell service-layout">\n'
              f'    <aside class="service-aside"><h2>{e(kind)}</h2><p>Published by Good Remedy. Reviewed {REVIEWED}.</p>'
              f'<p>General guidance, not legal, financial or other professional advice. Examples are illustrative.</p>'
              f'<p><a href="{crumbs[0][1]}">See all guides</a></p></aside>\n    <div>{sections}</div>\n  </div>\n</section>\n'
            + footer_cta(kind, "Bring one piece of work.", "Tell us what needs to happen and where it gets stuck. We will say whether there is a useful first step.",
                         f'<a class="button button-primary" href="/?from={path}#contact">Start a conversation</a>'))
    ld = [{"@type": "Article", "headline": data["h1"], "description": data["answer"], "author": {"@id": f"{SITE}/#organization"},
           "publisher": {"@id": f"{SITE}/#organization"}, "mainEntityOfPage": SITE + path}]
    return page(path, f"{data['h1']} | Good Remedy", data["meta_description"] or data["answer"], ld, main)


def card(num, title, sub, text, href, link):
    return (f'<article class="offer-card"><span class="offer-number">{num:02d}</span><h3>{e(title)}</h3>'
            + (f'<p class="offer-price">{e(sub)}</p>' if sub else "")
            + f'<p>{e(text)}</p><a href="{href}">{e(link)} <span aria-hidden="true">&rarr;</span></a></article>')


def services_hub():
    groups = {}
    for slug, (name, group, line) in SERVICES.items():
        groups.setdefault(group, []).append((slug, name, line))
    body = ""
    n = 0
    for group, items in groups.items():
        cards = ""
        for slug, name, line in items:
            n += 1
            cards += card(n, name, None, line, f"/business-services/{slug}/", "See the service")
        body += f'<section class="content-block"><p class="eyebrow dark-eyebrow">{e(group)}</p></section><div class="offer-grid" style="margin-bottom:64px">{cards}</div>'
    ops = "".join(f"<li>{e(name)}" + (f' (<a href="/business-services/guides/{g}/">guide</a>)' if g else "") + "</li>"
                  for name, _, g in OPERATIONS)
    main = (hero([("Business services", None)], "Business services", "Defined business work, finished.",
                 "Alongside its AI operations work, Good Remedy takes on bounded business work that a team needs finished but "
                 "lacks the capacity to carry: winning work, documents and records, and data cleanup. Each service has a defined "
                 "result, a stated boundary, and a person at Good Remedy who answers for it.",
                 '<a class="button button-primary" href="/?interest=service&amp;from=/business-services/#contact">Describe the work</a>'
                 '<a class="button button-quiet" href="/business-services/guides/">Buyer guides</a>')
            + f'\n<section class="section entry-section">\n  <div class="shell">\n{body}\n'
              '<section class="content-block"><p class="eyebrow dark-eyebrow">Recurring work, run as an operation</p>'
              '<h2>Some work is a queue, not a project.</h2><p>Good Remedy carries recurring queue work only as a managed '
              'operation: scoped through a pilot, run in your systems with your approval rules, and judged on an observed result. '
              f'Examples:</p><ul class="plain-list">{ops}</ul><p style="margin-top:20px"><a href="/transformation-implementation/">How a managed pilot works</a></p></section>'
              '<section class="content-block"><p class="eyebrow dark-eyebrow">How every service starts</p><p>Send a sample of the '
              'actual work. Scope, result, boundary and price are agreed in writing before anything begins. We do not invent facts, '
              'claims or credentials to make work look complete, and we say plainly when a job is not a fit.</p></section>'
              "\n  </div>\n</section>\n"
            + footer_cta("Business services", "Bring the work you need finished.",
                         "Describe the backlog, document set or process. We will tell you what we can deliver, in what time and at what price.",
                         '<a class="button button-primary" href="/?interest=service&amp;from=/business-services/#contact">Describe the work</a>'))
    ld = [{"@type": "CollectionPage", "name": "Business services", "url": f"{SITE}/business-services/"}]
    return page("/business-services/", "Business Services: Defined Business Work, Finished | Good Remedy",
                "Good Remedy takes on bounded business work: B2B appointment setting, RFP responses, contract and lease abstraction, "
                "SOP documentation, CRM and vendor data cleanup, and data migration.", ld, main)


def guides_hub(path, title, eyebrow, h1, lede, items, base):
    cards = "".join(card(i + 1, g["h1"], g["eyebrow"], g["answer"][:220].rsplit(" ", 1)[0] + "…", f"{base}{slug}/", "Read the guide")
                     for i, (slug, g) in enumerate(items))
    main = (hero([(title, None)], eyebrow, h1, lede, '<a class="button button-primary" href="/#contact">Start a conversation</a>')
            + f'\n<section class="section entry-section">\n  <div class="shell"><div class="offer-grid">{cards}</div></div>\n</section>')
    ld = [{"@type": "CollectionPage", "name": title, "url": SITE + path}]
    return page(path, f"{title} | Good Remedy", lede, ld, main)


def main():
    built = [services_hub()]
    built += [service_page(s) for s in SERVICES]
    for _, slug, _ in OPERATIONS:
        redirect(f"/business-services/{slug}/", "/business-services/")
    for slug in RETIRED:
        redirect(f"/business-services/{slug}/", "/business-services/")
    sg = C["service_guides"]
    built.append(guides_hub("/business-services/guides/", "Business service guides", "Buyer guides",
                            "What to outsource, and what to keep.",
                            "Practical guides for operators deciding whether to hand off document, record and queue work, and what a useful result looks like.",
                            list(C.get("tools", {}).items()) + list(C.get("examples", {}).items()) + list(sg.items()),
                            "/business-services/guides/"))
    built += [article_page(f"/business-services/guides/{k}/", v, [("Business service guides", "/business-services/guides/"), (v["eyebrow"], None)], "Buyer guide")
              for k, v in sg.items()]
    built += [tool_page(k) for k in C.get("tools", {})]
    built += [example_page(k) for k in C.get("examples", {})]
    for slug in RETIRED_GUIDES:
        redirect(f"/business-services/guides/{slug}/", "/business-services/guides/")
    ag = C["ai_guides"]
    built.append(guides_hub("/guides/", "Practical AI guides", "Practical guides", "Making AI work in the operation.",
                            "Guides for business owners, operators and implementation partners on scoping, connecting and repairing AI-assisted work.",
                            list(ag.items()), "/guides/"))
    built += [article_page(f"/guides/{k}/", v, [("Practical AI guides", "/guides/"), (v["eyebrow"], None)], "Practical guide")
              for k, v in ag.items()]
    (ROOT / "tools" / "built_pages.txt").write_text("\n".join(built) + "\n")
    sitemap(built)
    print(len(built), "pages;", len(OPERATIONS) + len(RETIRED) + len(RETIRED_GUIDES), "redirects")


TOOL_CSS = """<style>
.readiness-form fieldset{margin:0 0 14px;padding:20px 22px;border:1px solid var(--line);border-radius:16px;background:var(--paper)}
.readiness-form legend{padding:0 6px;font-weight:850;color:var(--ink)}
.readiness-form .q-text{margin:0 0 12px;color:var(--slate)}
.readiness-form .choices{display:flex;flex-wrap:wrap;gap:8px}
.readiness-form .choices label{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border:1px solid var(--line);border-radius:999px;background:#fff;cursor:pointer;font-size:.92rem}
.readiness-form .choices input{accent-color:#665313}
.readiness-form .choices label:has(input:checked){border-color:#665313;background:#f6edcc}
.readiness-form .choices input:focus-visible{outline:2px solid #665313;outline-offset:2px}
.readiness-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 20px}
.readiness-bar [data-readiness-progress]{margin-right:auto;color:var(--slate);font-weight:800}
.readiness-bar button{border:1px solid var(--line);border-radius:999px;background:#fff;padding:9px 16px;font:inherit;font-weight:800;cursor:pointer}
.readiness-result{position:sticky;top:110px;padding:24px;border:1px solid var(--line);border-radius:20px;background:#fff}
.readiness-result h2{font-size:1.4rem}.readiness-result h3{margin:18px 0 8px;font-size:1rem}
.readiness-result li strong{color:var(--ink)}.readiness-note{margin-top:16px;font-size:.86rem;color:var(--slate)}
@media (max-width:900px){.readiness-result{position:static}}
@media print{.site-header,.site-footer,.service-footer-cta,.hero-actions,.readiness-bar button,.skip-link{display:none!important}
.service-hero{padding:0!important;background:none!important;color:#000!important}.service-hero h1,.service-hero p{color:#000!important}
.readiness-result{position:static;border:0}.readiness-form fieldset{break-inside:avoid}}
</style>"""


def tool_page(slug):
    """An interactive checklist. Logic is shared (assets/readiness-check.js); copy and questions come from the inventory."""
    t = C["tools"][slug]
    path = f"/business-services/guides/{slug}/"
    from urllib.parse import quote
    cta_href = f"/?interest=service&amp;work={quote(t['work'])}&amp;from={quote(path)}#contact"
    fields = ""
    for i, q in enumerate(t["questions"], 1):
        opts = [("yes", "Yes"), ("notyet", "Not yet"), ("unsure", "Unsure")] + ([("na", "N/A, confirmed none apply")] if q["na"] else [])
        radios = "".join(f'<label><input type="radio" name="q{i}" value="{v}"> {e(l)}</label>' for v, l in opts)
        acts = "".join(f' data-action-{k}="{e(q["action_" + k])}"' for k in ("notyet", "unsure") if q.get("action_" + k))
        fields += (f'<fieldset data-question data-number="{i:02d}" data-label="{e(q["label"])}" data-action="{e(q["action"])}"{acts}'
                   + (" data-critical" if q["critical"] else "")
                   + f'><legend>{i:02d} · {e(q["label"])}</legend><p class="q-text">{e(q["q"])}</p><div class="choices">{radios}</div></fieldset>')
    copy_attrs = "".join(f' data-copy-{k}="{e(v)}"' for k, v in t["copy"].items())
    footer = e(t["footer"])
    for text, url in t.get("links", {}).items():
        footer = footer.replace(e(text), f'<a href="{e(url)}" rel="noopener">{e(text)}</a>', 1)
    related = " · ".join(f'<a href="{href}">{e(label)}</a>' for label, href in t["related"])
    main = (hero([("Business service guides", "/business-services/guides/"), (t["title"], None)], t["eyebrow"], t["h1"], t["answer"],
                 f'<a class="button button-primary" href="#check">Start the checklist</a>'
                 f'<a class="button button-quiet" href="/business-services/{t["service"]}/">{e(t["service_button"])}</a>')
            + f'''
<section class="section section-white" id="check">
  <div class="shell service-layout">
    <aside class="readiness-result" data-readiness-result aria-live="polite"></aside>
    <div><p class="eyebrow dark-eyebrow">The checklist</p><p>{e(t["instructions"])}</p>
      <form class="readiness-form" data-readiness{copy_attrs}>
        <div class="readiness-bar"><span data-readiness-progress aria-live="polite"></span><button type="button" data-readiness-print>Print or save</button><button type="reset">Reset</button></div>
        {fields}
      </form>
      <p class="readiness-note">{footer}</p>
    </div>
  </div>
</section>
'''
            + footer_cta(t["cta_eyebrow"], t["cta_heading"], t["cta"],
                         f'<a class="button button-primary" href="{cta_href}">{e(t["cta_label"])}</a>'
                         f'<p style="margin-top:18px">{related}</p>'))
    ld = [{"@type": "WebPage", "name": t["title"], "description": t["meta_description"], "url": SITE + path,
           "publisher": {"@id": f"{SITE}/#organization"}}]
    out = page(path, f"{t['title']} | Good Remedy", t["meta_description"], ld, main)
    f = ROOT / path.strip("/") / "index.html"
    f.write_text(f.read_text().replace("</head>", TOOL_CSS + "\n</head>").replace("</body>", '<script src="/assets/readiness-check.js" defer></script>\n</body>'))
    return out

EXAMPLE_CSS = """<style>
.example-banner{margin:0 0 28px;padding:16px 20px;border:1px solid #d8c27a;border-left:4px solid #665313;border-radius:12px;background:#fbf5e1;color:var(--ink);font-weight:700}
.example-table caption{caption-side:top;text-align:left;padding:0 0 6px;color:#665313;font-size:.75rem;font-weight:850;letter-spacing:.06em;text-transform:uppercase}
.example-table td:first-child{color:var(--ink);font-weight:700}
.example-block{margin:0 0 28px}
@media (max-width:700px){.example-table thead{position:absolute;left:-10000px}.example-table,.example-table tbody,.example-table tr,.example-table td{display:block;width:100%}
.example-table tr{border-top:1px solid var(--line);padding:10px 0}.example-table td{border:0;padding:4px 0}
.example-table td::before{content:attr(data-label);display:block;color:var(--ink);font-size:.72rem;font-weight:850;letter-spacing:.06em;text-transform:uppercase}}
</style>"""


def example_blocks(items):
    parts = []
    for b in items:
        if "table" in b:
            t = b["table"]
            head = "".join(f'<th scope="col">{e(h)}</th>' for h in t["headers"])
            rows = "".join("<tr>" + "".join(f'<td data-label="{e(t["headers"][i])}">{e(c)}</td>' for i, c in enumerate(r)) + "</tr>"
                           for r in t["rows"])
            cap = f'<caption>{e(t["caption"])}</caption>' if t.get("caption") else ""
            parts.append(f'<div class="example-block"><table class="example-table">{cap}<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        else:
            parts.append(blocks([b]))
    return "".join(parts)


def example_page(slug):
    """A static worked example. Every page states that its content is fictional, before and within the sample."""
    x = C["examples"][slug]
    path = f"/business-services/guides/{slug}/"
    from urllib.parse import quote
    cta_href = f"/?interest=service&amp;work={quote(x['work'])}&amp;from={quote(path)}#contact"
    banner = f'<p class="example-banner" role="note">{e(x["banner"])}</p>'
    sections = "".join(
        f'<section class="content-block"><h2>{e(sec["heading"])}</h2>'
        + (f'<span class="example-label">Fictional</span>' if any("table" in b for b in sec["blocks"]) else "")
        + example_blocks(sec["blocks"]) + "</section>" for sec in x["sections"])
    footer = e(x["footer"])
    for text, url in x.get("links", {}).items():
        footer = footer.replace(e(text), f'<a href="{e(url)}" rel="noopener">{e(text)}</a>', 1)
    related = "<br>".join(f'<a href="{href}">{e(label)}</a>' for label, href in x["related"])
    main = (hero([("Business service guides", "/business-services/guides/"), (x["title"], None)], x["eyebrow"], x["h1"], x["answer"],
                 f'<a class="button button-primary" href="{cta_href}">{e(x["cta_label"])}</a>'
                 f'<a class="button button-quiet" href="/business-services/{x["service"]}/">See the service</a>')
            + f'\n<section class="section section-white">\n  <div class="shell service-layout">\n'
              f'    <aside class="service-aside"><h2>Illustrative example</h2><p>Published by Good Remedy. Reviewed {REVIEWED}.</p>'
              f'<p>Everything in this example is fictional. It shows the form of the work, not a client result, and it is not legal, '
              f'financial or other professional advice.</p><h2>Related</h2><p>{related}<br><a href="/business-services/guides/">See all guides</a></p></aside>\n'
              f'    <div>{banner}{sections}' + (f'<p class="readiness-note" style="color:var(--slate);font-size:.9rem">{footer}</p>' if footer else "")
            + "</div>\n  </div>\n</section>\n"
            + footer_cta(x["cta_eyebrow"], x["cta_heading"], x["cta"],
                         f'<a class="button button-primary" href="{cta_href}">{e(x["cta_label"])}</a>'))
    ld = [{"@type": "Article", "headline": x["h1"], "description": x["meta_description"], "author": {"@id": f"{SITE}/#organization"},
           "publisher": {"@id": f"{SITE}/#organization"}, "mainEntityOfPage": SITE + path}]
    out = page(path, f"{x['title']} | Good Remedy", x["meta_description"], ld, main)
    f = ROOT / path.strip("/") / "index.html"
    f.write_text(f.read_text().replace("</head>", EXAMPLE_CSS + "\n</head>"))
    return out


def sitemap(built, today="2026-12-10"):
    """Keep the corporate entries, replace the acquisition entries with the pages just built."""
    import re
    path = ROOT / "sitemap.xml"
    entries = re.findall(r"  <url>.*?</url>", path.read_text())
    keep = [u for u in entries if not re.search(r"<loc>https://grmove.com/(business-services|guides)/", u)]
    keep = [re.sub(r"(<loc>https://grmove.com/</loc><lastmod>)[^<]+", r"\g<1>" + today, u) for u in keep]
    new = [f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq>"
           f"<priority>{'0.8' if p.count('/') <= 3 else '0.7'}</priority></url>" for p in built]
    path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                    + "\n".join(keep + new) + "\n</urlset>\n")


if __name__ == "__main__":
    main()
