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

## Run 2026-12-08 — 0 applications submitted

**Why nothing was submitted:** this session can read some job pages (job-boards.greenhouse.io, jobs.lever.co, wellfound.com, linkedin.com guest search) through the fetch tool, but it cannot submit forms. Shell/browser egress to greenhouse, lever and ashby is blocked, and there is no logged-in browser. Blocked even for reading: api.ashbyhq.com, boards-api.greenhouse.io, remotive.com, himalayas.app, crossover.com, builtin*.com, jobs.dcg.co. LinkedIn guest search returned 429 after one query.

FX assumption (not a live rate): 1 USD ≈ ₹88. Threshold ₹42L/yr ≈ $47.7k/yr.

### REVIEW — strong, needs your input (ranked)

| # | Company | Role | Remote eligibility | Salary | INR/yr (min) | Match | Status | Job URL | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | YipitData | Senior Data Engineer – Global Team (India) | India Remote (verified open 2026-12-08) | Not on posting. Company Wellfound band $100k–200k (company-wide, not role-specific) | unknown | 88% | REVIEW | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 | Spark/PySpark/SQL/Delta/Databricks core; dbt/Snowflake nice-to-have. US overlap during onboarding, then IST + 1–2 US meetings/wk. Form requires: **minimum yearly salary in INR**, notice period/start date, **employment gaps** (resume ends Jan '26), why leaving, people-management experience, LinkedIn URL, reference-call acknowledgement. Apply yourself — best lead this run. |
| 2 | Jobgether → unnamed US healthcare-tech | Senior Data Engineer | Remote, India only; contractor (no India entity) | Not stated | unknown | 80% | REVIEW | https://jobs.lever.co/jobgether/4580a943-de98-4496-8ef2-d5905953cadc | Python, advanced SQL, Databricks/Snowflake, Synapse/SQL Server, Power BI. US East Coast hours. Intermediary. |
| 3 | IDT (also via Jobgether) | Senior Data Engineer (with AI/ML experience) | Remote, "Only accepting applicants from INDIA" | Not stated; B2B (USD gross) or FTE | unknown | 70% | REVIEW | https://jobs.lever.co/idt/5156a826-424f-46da-aa38-e86aec3b36aa | Duplicate: jobs.lever.co/jobgether/7e0d717e-d0b4-4eaa-bcd6-5a58e63b50bb. Requires Kafka, Hadoop, PL/SQL, Snowflake/Redshift — Kafka not on resume. 6+ yrs. |
| 4 | Mercor (contract) | Data Engineer / Analytics Engineer | Remote India (per foundit snippet) | $35–70/hr | ≈ ₹64L (40h/wk × 52, estimate) | ~70% | REVIEW (unverified) | https://www.foundit.in/job/data-engineer-analytics-engineer-remote-35-70-hr-call-for-referral-india-40584662 | Hourly contract; posting date and live status unknown. |
| 5 | Crossover / IgniteTech | Lead Data Engineer | Any country (per search snippet) | $60k/yr ($30/hr × 40 × 50) | ≈ ₹52.8L | ~65% | REVIEW (unverified) | https://www.crossover.com/job-roles/finance/t-a0sIj000001G9h0IAC/ignitetech-lead-data-engineer | crossover.com blocked here. Contractor, long assessment-based process. |
| 6 | Sardine | Analytics Engineer | India Remote | INR 34–50L + equity | ₹34L (min) | 65% | BORDERLINE | https://jobs.dcg.co/companies/sardine/jobs/65884289-analytics-engineer | Min below ₹42L; range overlaps. dbt/Snowflake/Metaplane. Listing may be 6+ months old. |
| 7 | Billigence | Senior Data Engineer – Azure Databricks | India Remote, contractor | Not stated | unknown | 85% | REVIEW (still unverified) | https://builtin.com/job/senior-data-engineer-azure-databricks/8738671 | Carried over from Oct. Y-Axis copy says expiry 11 Jun '26 — likely closed. |

### REJECT

| Company | Role | Reason |
|---|---|---|
| Opvia | Senior Data Engineer (Remote India) | ₹24–28 LPA, below threshold |
| Opvia | Senior Analytics Engineer | ₹15–25L, below threshold |
| EazyML | Senior Data Engineer (wellfound 4791926) | ₹17–40L, min below threshold |
| Jobgether | Big Data Engineer (Cassandra) | ₹5–20L; Cassandra-ops focus, mismatch |
| Indeed listing | Senior Data Engineer (Azure Databricks Lakehouse) | Up to ₹1.5L/month |
| DistantJob | Senior Data Engineer (greenhouse 8538500002) | SQL Server/PowerShell focus, country eligibility unstated |
| Persistent, UPS, Claidroid, Harris Computer | Databricks senior roles (LinkedIn) | City-based (Pune/Chennai), not remote; no salary |
| Inflect, Rad AI, Cortex, SmarterDx, CodePath, Ondo Finance, Livefront, IT Associates, Oowlish | Senior Data Engineer | US-only remote |
| Closed (404 / redirect to board / 410) | Resilinc 98e013c3; Jobgether 0f35f05e, 4d426592, 70ec7a0c, ad30c647, c6108318; Alimentiv fcc7752c; Motive 8019003002; Nearform 6251225003; Oportun 4740187005; YipitData 7140674; Wellfound 4555224 (₹50–60L remote DE) | Expired |

### Summary
- Found ~45 · Qualifying (verified open + India remote + strong match): 1 (YipitData; salary unstated) · Applied: 0 · Review: 7 · Rejected: ~38
- Highest stated pay meeting the minimum: Mercor $35–70/hr (unverified). Highest match: YipitData 88%.
