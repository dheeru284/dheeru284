# Job search tracker

## Run 2026-10-07 — no applications submitted

Blocker: this cloud session's egress proxy blocks job sites (lever.co, greenhouse.io, ashbyhq.com, remoterocketship.com, etc.), so no posting could be opened, verified (India eligibility, salary, still open) or applied to. Only web-search snippets were available. Nothing below is verified.

Resume facts used: ~10 yrs; Azure Databricks, Spark/PySpark, ADF, Synapse, Fabric, SQL, Python, dbt, Snowflake; no Kafka/Airflow/Terraform/AWS depth listed; last role Akamai Mar '22–Jan '26. Based in Bengaluru.

| Company | Role | Source | Status | Notes |
|---|---|---|---|---|
| Billigence | Senior Data Engineer (Azure Databricks), India – Remote | remoterocketship.com listing | REVIEW (unverified) | Strong stack match (Databricks, Delta, Synapse). Salary not seen. Check on employer site. |
| Mutt Data | Data Engineer Senior – Databricks | jobs.lever.co/muttdata/e3e183ff-ecf5-435a-a218-20f846007c8a | REVIEW (unverified) | "Work from anywhere" claim in snippet; India eligibility and salary unconfirmed. |
| Care Access | Senior Data Engineer | job-boards.greenhouse.io/careaccess/jobs/4112890009 | REVIEW (unverified) | 100% remote; Databricks/SQL/dbt/Python/Azure match. Country eligibility and salary unknown. |
| Climb AI | Senior Data Engineer | jobs.ashbyhq.com/climb-ai/3d29064b-fb8e-45c6-878f-b88313c6325e | REVIEW (unverified) | Databricks platform modernization; location rules unknown. |
| Jobgether | Data Engineer (Azure/Databricks) | jobs.lever.co/jobgether/b33f80b5-6d9b-4601-926d-f2fdaab84cfb | REVIEW (unverified) | Aggregator/intermediary; find the real employer. |
| Weekday (client) | Senior Data Engineer, Fabric + Databricks | Weekday | REJECT | Listed ₹20–40 lakh/yr; minimum is below ₹42 lakh. |
| External Global | Sr. Databricks Engineer | dreamworkhq.com | REJECT | USA-only remote, $106–140k, requires Databricks Pro cert. |

## UAE check 2026-10-07 — no remote-from-India roles found

Search snippets only (job sites are blocked, nothing opened or applied to). UAE roles found are on-site/hybrid in Dubai/Abu Dhabi, which needs relocation, so REJECT for remote-from-India:
- Cognizant — Senior Databricks Engineer (Dubai/Abu Dhabi)
- BigTapp/Claids — Senior Data Engineer, Azure Databricks, banking (Dubai); also needs banking domain experience
- IDC Technologies — Senior Azure Data Engineer, 7–10 yrs (UAE)
- Al-Futtaim Group — Data Engineer, Azure/Databricks (Dubai)
- Senior Data Engineer, Databricks/Fabric (Abu Dhabi, posted 7 Jul 2026)
Salary context: UAE data engineer averages about AED 12.7–13.4k/month, roughly ₹3.0–3.2 lakh at about ₹24/AED (assumed rate, not live). Your ₹3.5 lakh/month floor is about AED 14.5–15k, so many UAE roles would be borderline anyway.

## UAE ~AED 25k/month search 2026-10-07 — NOT applied (job sites blocked; user approval needed)

Unverified, from search snippets. Work mode matters: your earlier rule was fully remote or <=4 office days/month.

| Company | Role | Salary | Work mode | Source | Status |
|---|---|---|---|---|---|
| (unnamed) | Senior Data Engineer, Azure Data Platform & Analytics, Dubai | AED 28–38k/mo | unknown | freehire.me / GulfTalent-type listing | REVIEW — salary fits, mode unknown |
| (unnamed) | Lead Data Engineering – Platform Ops | AED 35–50k/mo | unknown | freehire.me | REVIEW — may exceed experience scope (lead/ops) |
| EXL | Lead Data Engineer – Azure + Fabric | not seen | unknown | dreamworkhq.com/job/d179aae1-986a-4f43-b161-210b717494bb | REVIEW — strong stack fit, 8+ yrs; location unclear |
| Eutopia Solutions | Data Engineering Lead (Dubai) | not seen | unknown | freehire.me | REVIEW |
| (unnamed) | Azure Data Engineer (Data Lake Ownership) | not seen | unknown | gulftalent.com/uae/jobs/azure-data-engineer-data-lake-ownership-602082 | REVIEW |
| Keyrock | Senior Data Engineer, Abu Dhabi | AED 15–23k/mo | unknown | search snippet | REJECT — min below target |
Some UAE Lead roles are hybrid 3 days office / 2 remote, which breaks the 4-days-per-month rule.

## Verification after network change 2026-10-07
- Mutt Data (Lever): open, but "Remote - Latam" only, India not allowed -> REJECT.
- Care Access (Greenhouse 4112890009): posting URL redirects to the company board (likely closed); board lists US/Poland/Brazil only, no India -> REJECT.
- Climb AI (Ashby): page is JavaScript-rendered, details not readable without a browser -> still REVIEW.
- Billigence, EXL: remoterocketship.com and dreamworkhq.com still blocked by proxy -> still REVIEW.
- Reachable now: lever.co, greenhouse.io, ashbyhq.com, linkedin.com. Still blocked/403: bayt.com, gulftalent.com, ae.indeed.com, naukri.com, remoterocketship.com, dreamworkhq.com.

## Run 2026-12-03 — 0 applications submitted, 2 roles need your input

Access this run: job-boards.greenhouse.io and LinkedIn's public job pages were readable. Blocked or unusable: boards-api.greenhouse.io, api.lever.co / api.ashbyhq.com, builtin.com, remotive.com, databricks.com. jobs.lever.co answered 404 for every page, even whole company boards, so Lever postings could not be checked.
Scanned: about 110 Greenhouse company boards, plus LinkedIn searches limited to remote India roles from the last 14 days (9 job titles, 302 unique postings). Not one India-eligible posting showed a salary. Your rules put roles with unknown pay in REVIEW, so nothing was submitted.

### Needs your input (REVIEW)
| Company | Role | Remote eligibility | Salary | Match | Job URL | Status | Notes |
|---|---|---|---|---|---|---|---|
| YipitData | Senior Data Engineer – Global Team (India) | India Remote (stated) | Not disclosed ("competitive") | ~85% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 | REVIEW – salary unknown | Open on 2026-12-03. Asks for 6+ yrs, PySpark, SQL, Delta and Databricks; Airflow, dbt and Snowflake are nice-to-have. Overlap with US hours during onboarding, then IST except 1–2 days a week. First hire on the team, with a path to lead it. Strong fit with your Databricks/Spark work at Microsoft and Akamai. |
| JumpCloud | Staff Data Engineer, India | Remote ("all roles remote unless specified") | Not disclosed | ~70% | https://www.linkedin.com/jobs/view/4492634135 | REVIEW – salary unknown, skill gap | Asks for 10–12 yrs (you have ~10), cloud DW/lakehouse, data modeling and expert SQL/Python. Also wants batch plus streaming, Kafka and Airflow; your resume has no Kafka or production Airflow (Airflow appears only in coursework). |

### Rejected this run
| Company | Role | Reason |
|---|---|---|
| Canonical | Python & Kubernetes Software Engineer – Data (Worldwide) | Kubernetes/containers required, not on resume; more software engineering than data engineering |
| Canonical | Engineering Manager – Data Platform (Worldwide) | People-manager role; resume does not show it |
| Sumo Logic | Sr Data Engineer (Noida) | Hybrid in Noida, needs relocation |
| Kaplan | Data Engineering Architect | Hybrid: 2 days a week in the Bengaluru office, more than your ≤4 days/month rule |
| AgileEngine | Data Engineer ID89384 | Mid-level (2+ yrs); GCP/BigQuery mandatory; paid in INR, probably below the floor |
| Dataiku | Sr Data Platform Engineer | Remote only in France, Spain or UK |
| Resilinc (Lever 98e013c3, db05e6d3), Jobgether (Lever 0f35f05e, c44864eb, 6b0c5357) | Senior Data Engineer variants | Lever returned 404, so these could not be verified; probably closed |
| ~290 LinkedIn "remote" India listings (Wolters Kluwer, Commonwealth Bank, Autodesk, Atlassian, Zillow, etc.) | Various | No salary shown, and most do not say the role is remote (LinkedIn's remote filter is unreliable). Not individually tracked. |
