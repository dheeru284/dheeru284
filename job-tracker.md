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

## Run 2026-12-14 — no applications submitted

Blockers this run:
- The proxy again blocks most job sources (Indeed, Remotive, RemoteOK, Himalayas, WeWorkRemotely, Jobicy, Working Nomads, Greenhouse/Lever APIs, mongodb/elastic/databricks careers). LinkedIn's public job search and Greenhouse board pages work.
- No logged-in LinkedIn or ATS session, so applications can't be submitted from here, even for verified roles.
- No role found states both remote-from-India eligibility and a salary at or above ₹42 lakh/yr. India-based postings almost never publish pay.

Method: LinkedIn public search (location India, Remote filter, past week) for 8 title variants → 124 unique postings. Checked details on 15. Also web searches for worldwide-remote Databricks roles and Greenhouse boards (Canonical, Grafana, GitLab, Sourcegraph). The LinkedIn "Remote" filter is unreliable: DriveWealth was tagged remote but says Hyderabad hybrid only.

### REVIEW (pay likely ≥ ₹42L at staff/principal level, but not stated; remote status not confirmed)
| Company | Role | Location | LinkedIn job ID | Match | Notes |
|---|---|---|---|---|---|
| ServiceTitan | Staff Data Engineer | Bengaluru | 4498713961 / 4483118801 | ~65% | 8+ yrs; Spark, Snowflake, dbt match; Kafka, Scala, Java not on resume |
| Okta | Staff Data Platform Engineer | Bengaluru | 4499141129 | ? | Details not loaded (rate-limited) |
| Zocdoc | Staff Analytics Engineer | Pune | 4498459383 | ? | Details not loaded |
| Autodesk | Principal Data Engineer | Bengaluru | 4498669795 / 4498676600 | ? | Details not loaded |
| Walmart Global Tech | (IND) Staff, Data Engineer | Bengaluru | 4483043425 / 4483037777 | ? | Details not loaded |
| Gen | Senior Principal Data Engineer / Staff Data Engineer | Chennai / Pune | 4401602479, 4474057758 | ? | Details not loaded |
| TEGNA | Lead Data Engineer – Snowflake | Bengaluru/Chennai | 4499379181 | ~65% | 10+ yrs; Snowflake, dbt match; AWS/Airflow light on resume |
| Applied Systems | Staff Data Engineer | Bengaluru | 4499333289 | ~55% | GCP/BigQuery/Airflow; mixed remote/in-person |
| Canonical | Python & Kubernetes Software Engineer – Data, Workflows, AI/ML & Analytics | Home based – Worldwide | job-boards.greenhouse.io/canonical | ~55% | Explicitly worldwide; software-engineering heavy (K8s not on resume); pay not shown |
| Canonical | Engineering Manager – Data Platform | Home based – Worldwide | job-boards.greenhouse.io/canonical | ~50% | Resume shows no people-management |
| BairesDev | Databricks Data Engineer | Worldwide (snippet) | remotive.com (blocked) | ~70% | Mostly LATAM contractors; India eligibility and pay unverified |

### REJECT
- DriveWealth, Senior Data Engineer (4499736115): Hyderabad hybrid only, no remote.
- ASAPP, Lead Data Engineer (4501317174): perks point to office-based work in Bengaluru (onsite meals).
- Billigence, Senior Data Engineer – Azure Databricks: listing expired 11 Jun 2026; it was a 6-month contract.
- Weekday / NewVision Databricks listings: stated ₹15–30 LPA and ₹12–25 LPA, below ₹42 LPA.
- GitLab database roles: Canada/US only.
- Canonical Data Infrastructure (Kafka/OpenSearch) roles: EMEA only.
- IBM, UPS, UST, EXL, Infosys and other services-firm roles: India office/services pay bands, generally below threshold.
