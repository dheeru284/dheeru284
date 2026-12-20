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

## Run 2026-12-20 — 0 applications submitted, 8 roles need your review

**Why nothing was submitted:** no role passed every check. None of the India-eligible roles states a salary, so the ₹42 lakh/yr floor can't be confirmed. The forms also ask things your resume doesn't answer: notice period, current CTC, expected salary, and why you've been between jobs since Jan 2026. In addition, the Greenhouse/Lever/Ashby forms use reCAPTCHA, and this session has no browser login.
**Network:** Greenhouse, Lever and Ashby job pages loaded. Blocked: Workable, Remotive, Built In, Indeed, Keka, Himalayas, Wellfound API, and the public ATS JSON APIs. I couldn't verify any listing hosted on those sites.
**FX assumption:** about ₹95 per USD (cached quotes from 21 May 2026 show 94.7–96.5; I couldn't get a live rate). The ₹42 L/yr floor is roughly $44k/yr, or about $21/hr at 40 h/week.
**Resume note:** the resume shows the email bhumireddy1706@gmail.com and puts you in Bengaluru. Applications would use the resume's details.

### Strong opportunities not yet applied (REVIEW)

| # | Company | Role | Location / remote | Salary | Match | Job URL | Date found | Blocker |
|---|---|---|---|---|---:|---|---|---|
| 1 | YipitData | Senior Data Engineer – Global Team (India) | India Remote, IST hours, 1–2 days/week US overlap | Not stated ("competitive"); form asks minimum INR salary | 88% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 | 2026-12-20 | Salary unknown. Form needs your minimum INR salary (₹42 L+?), notice period, an explanation of the gap since Jan 2026, and agreement to reference calls. Posted Jul 2025 but still listed and open. Stack fits: Spark/PySpark/Databricks/Delta, 6+ yrs. |
| 2 | Jobgether partner (employer not named) | Senior Data Engineer / Analytics Data Architect | Remote — India | Not stated | 80% | https://jobs.lever.co/jobgether/d4666a43-75af-4021-becb-9a9132b20394 | 2026-12-20 | Intermediary; the real employer and pay are unknown. Databricks lakehouse and dimensional modeling for media analytics. |
| 3 | Smartsheet | Staff Engineer – Databricks | Bangalore, India (work mode not stated, probably hybrid) | Not stated; form requires current and expected comp | 72% | https://job-boards.greenhouse.io/smartsheet/jobs/8204366 | 2026-12-20 | Not confirmed remote (you're in Bengaluru, so office days may be fine). Needs 10+ yrs and Databricks Lakehouse (fits), plus Terraform, Kubernetes, Airflow/Airbyte and AWS/GCP (thin or missing on your resume). |
| 4 | Jobgether partner | Senior Data & AI Engineer | Remote — India | Not stated | 72% | https://jobs.lever.co/jobgether/35beb1dc-fe72-4b42-8a0f-1675af96964d | 2026-12-20 | Azure Databricks and ADF fit well. LLM/RAG/agent work is not on your resume. Intermediary, pay unknown. |
| 5 | Outmarket (AI for insurance) | Senior Data Engineer | Remote US; Remote India | Not stated | 62% | https://jobs.ashbyhq.com/outmarket/f1ad2211-ad8e-4c7d-8fd3-350904f24e2c | 2026-12-20 | Asks for ClickHouse/columnar stores and Temporal/Airflow/Dagster in production; your Airflow is coursework only. Postgres, SQL, Python and medallion pipelines fit. |
| 6 | Jobgether partner | Senior Data Engineer (Bengaluru, Remote) | Remote — India | Not stated | 62% | https://jobs.lever.co/jobgether/38a3aed3-79ad-4a6a-9a83-ea0b1e47b07f | 2026-12-20 | Airflow, Redshift and Terraform heavy, none of which is on your resume in depth. |
| 7 | Jobgether partner | Lead Data Engineer | Remote — India | Not stated | 60% | https://jobs.lever.co/jobgether/8440368f-e398-4019-b184-d80b414af73e | 2026-12-20 | GCP-centric and includes people management; your resume is Azure-centric. |
| 8 | Supabase | FinOps Data Engineer | Remote, Global ("we hire globally") | Not stated; ESOP, health cover | 55% | https://jobs.ashbyhq.com/supabase/73ddf93b-fe0c-455d-ba27-cdde0d3fb94f | 2026-12-20 | India is eligible, but the role wants strong AWS cost/FinOps, BigQuery, dbt and Terraform. Weak match. |

### Rejected this run
- Prompt (healthcare SaaS), Senior Data Engineer, $170–190K: "Remote" with US-only benefits (401k, commuter), so India is not confirmed eligible.
- Sumo Logic, Senior Data Engineer: Noida hybrid, which means relocation.
- StarTree, Software Engineer, Data (India Remote): Java distributed-systems platform engineering, which doesn't match your skills.
- Jobgether partner, Senior Data Engineer (Django/Postgres backend, b81fd9d4): backend developer role, which doesn't match.
- HackerRank, Lead Data Engineer: hybrid Bangalore, not remote.
- Twilio Staff Data Engineer (Remote Ireland), Mozilla Senior Data Engineer (Remote US), Reddit Analytics Engineer (Remote US), Affirm Analytics Eng (Remote Spain/Poland): India not eligible.
- G-P Data Engineer, Nearform Senior Data Engineer, YipitData Data Engineer 6703545, Acquia: postings closed.
- Weekday (₹20–40 L and ₹15–30 L), Hunarstreet (₹15–30 L), Shivaay/Qureos (₹15–24 L): minimum pay is below ₹42 L.
- Cynet Systems ($65–70/hr "worldwide") and Inficare ($62/hr): seen only on Remotive, which is blocked, so I couldn't verify them or find the employer page.

### Boards scanned (Greenhouse/Ashby/Lever), with nothing India-eligible in data
Greenhouse: gitlab, twilio, canonical, wikimedia, mozilla, reddit, affirm, smartsheet, sumologic, startree, bitgo, hackerrank, yipitdata, G-P, nearform, acquia and about 60 others. Ashby: about 70 boards, including ramp, supabase, lightdash, sarvam, Prompt, outmarket. Lever: jobgether, muttdata.
