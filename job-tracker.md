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

## Run 2026-12-18 — 0 applications submitted, 1 strong match needs your answers

Reachable this run: Greenhouse, Lever, Ashby (job pages and APIs), Wellfound, LinkedIn (rate-limited). Blocked: Indeed, Remotive, RemoteOK, Himalayas, WeWorkRemotely, Remote Rocketship, and several company career sites.
Scanned about 150 employer boards (Greenhouse/Lever/Ashby) plus web searches. FX: USD→INR taken as ~90 (estimate; the sources I found ranged 84–96, and I couldn't get a live rate).
Nothing was submitted. Every India-eligible match either has no published salary or has required form questions that need facts not on the resume. The forms also have a captcha (Cloudflare Turnstile/reCAPTCHA).

### Strongest: needs your input (REVIEW)
| Company | Role | Location | Salary | INR/yr (INR/mo) | Match | Job URL | Status | Found | Notes |
|---|---|---|---|---|---|---|---|---|---|
| YipitData | Senior Data Engineer – Global Team (India) | India Remote | $100k–$200k (Wellfound listing; not shown on Greenhouse) | ~₹90L (~₹7.5L/mo) at min | 85% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 (Greenhouse ID 7064418) | REVIEW | 2026-12-18 | PySpark/Databricks/Delta/SQL, 6+ yrs. IST hours after onboarding, with US overlap 1–2 days/week. Originally posted Jul 2025, reposted about 2 months ago. **Required questions:** years of Databricks/Snowflake (resume shows Databricks since Apr 2020, about 5.5 yrs, and the options may start at 6–7), years of Spark, minimum salary in INR, earliest start/notice, explanation for the employment gap since Jan 2026, people-management experience, LinkedIn URL, and a references acknowledgement. |

### Other India-remote, salary not published (REVIEW)
| Company | Role | Salary | Match | Job URL | Notes |
|---|---|---|---|---|---|
| Jobgether (partner co.) | Senior Data Engineer / Analytics Data Architect | not stated | 80% | https://jobs.lever.co/jobgether/d4666a43-75af-4021-becb-9a9132b20394 | Posted 2026-12-15. 5+ yrs; Databricks, Delta Lake, Databricks SQL; media data. Applications go through an intermediary. |
| Jobgether (partner co.) | Senior Data Engineer (Bengaluru, Remote) | not stated | 70% | https://jobs.lever.co/jobgether/38a3aed3-79ad-4a6a-9a83-ea0b1e47b07f | Posted 2026-12-17. 7+ yrs. Hours 3–11 PM IST. Must live in Bengaluru (you do). |
| Jobgether (partner co.) | Data Engineer – Level 3 | not stated | 70% | https://jobs.lever.co/jobgether/0052d452-1a24-4158-97cf-db31c9a1a09d | 6+ yrs, remote from India. Title below senior, so pay may be under your floor. |
| Jobgether (partner co.) | Lead Data Engineer | not stated | 65% | https://jobs.lever.co/jobgether/8440368f-e398-4019-b184-d80b414af73e | Posted 2026-12-17. Needs 2+ yrs of people management or formal tech leadership. Your resume shows only training/leadership skills. |
| Jobgether (partner co.) | Senior Data Engineer (Django/PostgreSQL) | not stated | 60% | https://jobs.lever.co/jobgether/b81fd9d4-6633-4de6-bde6-5387a1d476a4 | Needs Django ORM and app-level Python, which aren't on your resume. |
| Supabase | FinOps Data Engineer | not stated | 55% | https://jobs.ashbyhq.com/supabase/73ddf93b-fe0c-455d-ba27-cdde0d3fb94f | Remote, Global (full-time). Needs strong AWS + GCP billing, BigQuery, dbt, Terraform. Weak fit with your Azure background. |

### Rejected
- Globalization Partners: Software Architect – Data Platform, India Remote-First. Requires 15+ yrs (you have about 10).
- Remote.com: Senior Analytics Engineer. Posting closed. It was $42.75k min, about ₹38L, which is below your floor anyway.
- OKX / Binance / Airwallex data roles: located in SG/HK/TW, or "APAC remote" with India not listed.
- Twilio, Mozilla, Care Access, Climb AI, ClickHouse, Cohere, Plaid, OpenAI: US/EU-only or hybrid.
- Mutt Data: LatAm only. Canonical data infra roles: EMEA only, or a manager role from 2024.
- Capco, Smartsheet, HackerRank, Tide, Sumo Logic, Zscaler (India): office or hybrid, not remote. India office pay bands also likely below your floor.
- Jobgether (Lever), several postings found via search, and both Resilinc postings: closed (404).
- Billigence (Azure Databricks): contract role. The only figure found is a third-party estimate of ₹12–18L, which is below your floor.
