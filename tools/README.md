# Acquisition pages

`build_acquisition.py` renders the pages under `/business-services/` and `/guides/` from
`acquisition_content.json`, in the same design as the corporate service pages. It also writes the
sitemap entries for those pages. Run it from the repository root:

    python3 tools/build_acquisition.py

Edit the content in the JSON file and the service list in the script, then rebuild. Do not edit
the generated HTML by hand.

## Source and review (December 10, 2026)

The content is extracted from the retired pages at `23e6bad^`, the site before October 24, 2026.
Each of those pages was assessed individually:

| Standing | Pages | Treatment |
|---|---|---|
| Established offers | Managed pilot, readouts, workflow repair, partners | Corporate pages; unchanged |
| Credible bounded services | B2B appointment setting, RFP and bid response, contract abstraction, lease abstraction and critical dates, SOP and process documentation, CRM cleanup, vendor master cleanup, data migration and reconciliation, ecommerce catalog cleanup (one-time) | Restored at their original URLs. Old prices are removed: scope and price are agreed in writing after a sample. No delivery history is claimed, except that Good Remedy runs outbound for its own business development. |
| Illustrative applications | AR follow-up, renewal follow-up, supplier onboarding, order management, subcontractor certificate tracking, invoice intake | Listed on the hub as recurring work carried only as a managed operation (pilot). Old URLs redirect to the hub. |
| Educational discovery content | 6 AI implementation guides; 8 buyer guides tied to the services and applications above | Restored at original URLs with a review date. Price sentences are removed from the buyer guides. |
| Unsupported | Prior authorization, denial appeals, provider enrollment, AP/freight/CAM/deduction/warranty recovery, marketplace management, permit expediting, license renewals; their 4 buyer guides; the old start and payment pages | Not offered. Old URLs redirect (noindex) to the relevant hub. |

The six AI articles (`/articles/`) remain retired pending review against source 01.

## Wording edits

Wording edits to the retained text are listed in the dictionary `edits` used when the JSON was
created. They replace "launch" product language, the ongoing-maintenance product claim, and
sentences that relied on removed prices.
