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

## Run 2026-12-01 — 0 applications submitted

Network this run: jobs.lever.co reachable. Blocked: greenhouse.io, ashbyhq.com, remotive.com, teamtailor.com, databricks.com, jobicy.com, himalayas.app, workingnomads.com, api.lever.co, FX-rate APIs. So most leads could only be seen as search snippets. Lever applications also need a resume upload and a captcha, which this session can't complete. Nothing was submitted.

Lever's India-remote board (jobs.lever.co/jobgether?location=India) was read directly. All four roles are posted by Jobgether "on behalf of a partner company" that isn't named, so the employer can't be verified.

| Company | Role | Remote eligibility | Salary | INR/yr | Match | Job URL | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| Jobgether partner (unnamed) | Data Architect Lead (Fabric/Azure) | Remote, anywhere in India | INR 20–60 LPA | 20–60L | ~80% | https://jobs.lever.co/jobgether/db8be264-65ee-453a-b80c-fc83354ede3b | REVIEW (borderline) | Minimum is below ₹42L; the range overlaps it. Needs 2+ yrs of enterprise Fabric implementation. Resume shows Fabric at Akamai (2022–26) but not "implementation". Full-time. |
| Jobgether partner (unnamed) | Data Engineer (8 yrs) PySpark/Azure/Databricks | Remote, India | not stated | — | ~70% | https://jobs.lever.co/jobgether/2c34f67a-35ee-40a3-8178-6d95fbcde691 | REVIEW | Strong stack match, but healthcare data (claims/FHIR/EHR) is required. Optum "Housecalls" work is healthcare-adjacent; FHIR/EHR isn't on the resume. Salary unknown. |
| Jobgether partner (unnamed) | Azure Data Architect | Remote, India | not stated | — | ~75% | https://jobs.lever.co/jobgether/31e97ab4-4bb7-40c8-be8f-40362fd5e040 | REVIEW | ADF/Synapse/Databricks/Unity Catalog fit. Asks for 8+ yrs in data architecture and Erwin modelling, which the resume doesn't show. Salary unknown. |
| Jobgether partner (unnamed) | Senior Microsoft Fabric Data Engineer (Contract) | Remote, India | not stated | — | ~60% | https://jobs.lever.co/jobgether/3553d7f7-2072-4987-9dda-825a881fe9ba | REVIEW (weak) | Needs SAP ECC/S4 extraction, a BigQuery migration and MLflow, none of which are on the resume. Contract. |
| DISHER (client: supply chain org) | Senior Data Engineer | Remote, US | not stated | — | — | https://jobs.lever.co/disher/ebe682ca-72c5-4018-8dbc-cd08f69b1510 | REJECT | Requires US work authorization. |
| Jobgether | Senior Data Engineer (e535768e, 0f35f05e, c44864eb) | India | — | — | — | jobs.lever.co/jobgether/... | REJECT | Expired (404). |
| Resilinc | Senior Data Engineer (db05e6d3) | India remote | — | — | — | jobs.lever.co/resilinc/db05e6d3-... | REJECT | Expired (404). |
| Smart Working Solutions | Senior Data Engineer (Contract) TH003 | — | — | — | — | jobs.lever.co/smart-working-solutions/f3b3e018-... | REJECT | Expired (404). |
| Weekday clients | Senior Databricks / Fabric Data Engineer | India | INR 15–30 LPA / 11–50 LPA | — | — | apply.workable.com/weekday-1 | REJECT | Minimum is below ₹42L. |
| NewVison | Senior Azure Databricks Expert | Pune remote | INR 12–25 LPA | — | — | remotive (snippet) | REJECT | Below the salary floor. |
| Canonical | Data Engineer roles | EMEA only | — | — | — | greenhouse (snippet) | REJECT | India isn't eligible. Their worldwide data roles are Kafka infra or engineering manager, which don't match. |
| Inficare Technologies | Senior Databricks Data Engineer | Worldwide (snippet) | USD 62/hr | ~₹1.1 Cr/yr (est.: 40 h/wk, about ₹85/USD, rate not live) | ~65% | https://remotive.com/remote/jobs/data/senior-databricks-data-engineer-6270132 | REVIEW (unverified) | Highest pay seen this run. AWS-heavy (S3, Glue, Airflow); the resume lists AWS without depth. Remotive is blocked, so it couldn't be opened. |
| MediaRadar, Zensar, CAI, Billigence, Ness, phData, Firmable | Senior Data Engineer (Databricks/Snowflake) | India remote (snippets) | not stated | — | 70–85% | aggregator snippets | REVIEW (unverified) | Strong stack fit. Salaries undisclosed, so the ₹42L floor can't be confirmed. Host sites are blocked. Firmable (Australia) lists India remote and wants dbt + Snowflake + Spark. |

Carried over from earlier runs, still unverified: Billigence, Climb AI, EXL.

Summary: 22 found · 0 confirmed qualifying · 0 applied · 11 review · 11 rejected. Highest pay seen: Inficare USD 62/hr (unverified). Highest confirmed range: Data Architect Lead, ₹20–60 LPA.
