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

## Run 2026-12-19 — no applications submitted

Why nothing was submitted: this session can read Greenhouse and Lever job pages, but it cannot send application forms (no form submission, resume upload or CAPTCHA). The boards API and most aggregators (remotive, workable, builtin, remoterocketship, himalayas, llrpartners) are blocked by the session's network settings. Everything below was checked against the employer's own page unless it says otherwise.

FX used: about ₹88–90 per USD. This is an assumption, not a live rate. ₹42 lakh/yr is roughly USD 47k.

### Ready to apply — your action needed

| Company | Role | Remote eligibility | Salary | INR/yr (min) | Match | Job URL | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| YipitData | Senior Data Engineer – Global Team (India) | India Remote (stated on the employer page) | Not on the Greenhouse page. Wellfound shows USD 100–200k (unverified) | about ₹88L if the Wellfound figure is right | 85% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 | REVIEW → apply | Open. 6+ yrs; Spark/PySpark/SQL/Delta/Databricks are required (strong match with Microsoft and Akamai work). Airflow/dbt/Snowflake are nice-to-have. The form asks for your **minimum yearly salary in INR**. Suggested answer is ₹42,00,000 or higher, but you need to choose it. Several hours of US overlap during onboarding, then IST with 1–2 US-meeting days a week. |
| Karat | Senior Data Engineer (India) | Remote, but **Bengaluru residents only** (proof of address needed) | Not listed | unknown | 65% | https://job-boards.greenhouse.io/karat/jobs/8987809002 | REVIEW | Open (tagged New). 7+ yrs. Stack is Postgres/Redshift/Airflow/Terraform/Docker/AWS. Your resume shows Airflow only from coursework and no Terraform or Docker, so this is a weaker match. Hours are 3–11pm IST. The form requires a **sworn statement under penalty of law** and a "sole employment" confirmation, so you need to approve it yourself. |

### Rejected this run

| Company | Role | Reason |
|---|---|---|
| ASAPP | Lead Data Engineer (jobs.lever.co/asapp-2/56af50eb-…) | Hybrid in Bangalore/Chennai, not remote. Strong Snowflake/dbt stack; worth reconsidering only if hybrid is acceptable |
| HighLevel | Staff Engineer – Distributed Data Systems (India remote) | Database/infra engineering (sharding, NoSQL at 50k ops/s), not your profile |
| Onehouse | Sr SWE, Distributed Data Systems (India-Remote) | Java/C++ systems engineering, a major skill mismatch |
| G-P (Globalization Partners) | Staff / Senior Data Engineer, India | Postings closed. The only data engineering role left is in Poland |
| Resilinc | Senior Data Engineer / Staff DE (India remote) | All postings return 404 (closed) |
| FourKites | Senior Analytics Engineer – AI | Posting closed |
| Opvia | Senior Analytics Engineer (Wellfound) | 410 Gone |
| Climb AI | Senior Data Engineer (carried over) | United States remote only |
| Jobgether listings (several) | Senior DE / Data Platform | Closed (404), or an intermediary with ₹1–2L/month posted, below the floor |
| Weekday / Qureos / Tech Beam / Insight Global | Various India-remote DE | Posted pay is ₹15–40L/yr or $18–23/hr, below the floor |
| Billigence | Senior DE – Azure Databricks (carried over) | Aggregator copies only, and one shows it expired Jun 2026. Treat as closed |
| Inficare (Remotive) | Senior Databricks DE, worldwide, $62/hr | Could not open (remotive blocked). Needs AWS-heavy PySpark. Unverified |

### Summary
- Checked: about 20 postings. Qualifying candidates: 2 (both REVIEW). Applied: 0. Rejected: about 18.
- Highest compensation: YipitData, USD 100–200k (unverified Wellfound figure). Highest match: YipitData (85%).
- Searches mostly returned the same YipitData, Jobgether and Resilinc listings again. Very few India-remote postings publish a salary.
