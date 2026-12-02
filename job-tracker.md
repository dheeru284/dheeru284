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

## Run 2026-12-02: 0 applications submitted

Access this run: posting pages on jobs.lever.co and job-boards.greenhouse.io were reachable and read directly. The ATS APIs (Greenhouse/Lever/Ashby), remotive, himalayas, weworkremotely, workingnomads and FX-rate APIs were blocked. Ashby pages are JS-only and could not be read.
Boards scanned: Lever (jumpcloud, resilinc, jobgether, weekdayworks, 3pillarglobal, smart-working-solutions) and Greenhouse (yipitdata, oportun, globalizationpartners, gitlab, twilio, sumologic, grafanalabs, acquia, yugabyte), plus web searches.
Why nothing was applied to: none of the India-remote postings that are still open states a salary whose minimum is at least ₹42 LPA. Under the rules, an unstated or overlapping salary means REVIEW, not APPLY.

### Strong opportunities: REVIEW (need your call)

| Company | Role | Remote eligibility | Salary | Match | Job URL | Blocker / notes |
|---|---|---|---|---|---|---|
| Weekday (client) | Lead Data Architect (Microsoft Fabric) | Remote, anywhere in India | ₹20–60 LPA (₹1.67–5.0 L/mo) | 85% | https://jobs.lever.co/weekdayworks/9463e582-70f2-4621-bd90-d7e14d632a23 | Range overlaps your floor, but the minimum is below it. Stack fit is very strong: Fabric, ADF, Synapse, Databricks, PySpark, migrations. Needs 8+ yrs and 2+ yrs of Fabric (Akamai 2022–26 covers that). Recruiter-run; the client is unnamed. |
| Resilinc | Senior Data Engineer | India, Remote (fully remote company) | Not stated | 80% | https://jobs.lever.co/resilinc/98e013c3-84ff-4596-8712-6401c0fb3d55 | Databricks, Spark, Delta, Python/SQL, Azure preferred, 5+ yrs. ClickHouse and Terraform aren't on your resume. Salary unknown. |
| YipitData | Senior Data Engineer – Global Team (India) | India Remote | Not stated | 80% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 | Spark/PySpark, SQL, Databricks, 6+ yrs. Updated 2026-12-01 (originally posted Jul 2025). Salary unknown; YipitData is well funded. |
| JumpCloud | Staff Data Engineer, India | Remote within India only | Not stated | 60% | https://jobs.lever.co/jumpcloud/60f9796e-9f63-416e-8c7b-8e16cd2ee3dc | Needs 10–12 yrs plus Kafka, Airflow and Snowflake. Kafka isn't on your resume, and Airflow appears only in coursework. Staff level probably pays above your floor, but that isn't confirmed. |
| Billigence | Senior Data Engineer – Azure Databricks | India (Remote), contract | Not stated | 85% | https://builtin.com/job/senior-data-engineer-azure-databricks/8738671 | Six-month contract for a financial-services client. Aggregator listings only, one with an expiry date of Jun 2026, so likely stale. Check the employer's site. |

### Rejected

| Company | Role | Reason |
|---|---|---|
| Globalization Partners | Software Architect – Data Platform (India, Remote-First) | Needs 15+ yrs, including 3+ as an architect. Insufficient experience. |
| Sumo Logic | Senior Data Engineer | Hybrid in Noida, not remote. Also AWS-centric. |
| Oportun | Senior Data Engineer (R14287) | Posting closed (redirects to board). |
| Jobgether | Several India SDE / Fabric postings (incl. ₹42 LPA and ₹11–50 LPA ones) | All return 404, so closed. |
| Resilinc | Staff Data Engineer – AI Solutions; 2nd SDE posting | Closed (404). |
| 3Pillar, Smart Working, SugarAI, dbt Labs, Acquia, Spark Advisors postings from search | — | Closed (404 or redirect). |
| Twilio | Staff Data Engineer | Remote – Ireland only. |
| GitLab | Staff Data Analyst (Bangalore) | Analyst role, not remote. Other GitLab data roles are US/Canada/UK only. |
| Weekday | Senior DE (₹20–40 LPA) | Maximum is below your floor. |
| GlobalLogic / Dice USD listings | Senior DE | US work authorization required. |
