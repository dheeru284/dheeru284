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

## Run 2026-12-24: 0 applications submitted, 6 new entries to review

**Why nothing was submitted:** none of these India-remote roles states a salary, so none can be shown to clear ₹42 L/yr. AHEAD's Lever form also requires current salary, expected salary and joining date (not on the resume) and uses hCaptcha. The others apply through LinkedIn sign-in or the employer's site.
**FX:** about ₹92.4 per USD (21 Dec close, web search), so ₹42 L/yr is about $45,450.
**Method:** 501 LinkedIn postings from the last 2 days (India and worldwide remote searches, 84 requests, none failed). 367 matched by title and had not been tracked by ID; all 367 descriptions were scanned by keyword and the closest read. 63 employer boards on Greenhouse, Ashby and Lever were checked; 42 more could not be read, including Jobgether (timeout).

### New: REVIEW (salary not stated on any of them)
| # | Company | Role | Remote eligibility | Match | Job URL | Source | Job ID | Date found | Notes |
|---|---|---|---|---:|---|---|---|---|---|
| 1 | indigoChart | Senior Data Engineer / Associate Data Architect, Microsoft Fabric | "100% remote from anywhere in India", Mumbai/Pune preferred | 88% | https://www.linkedin.com/jobs/view/4505946976 | LinkedIn | 4505946976 | 2026-12-24 | Fabric, PySpark, SQL, Power BI. Asks 6–8 yrs, so pay may be below the floor: ask first. DP-700 is optional |
| 2 | AHEAD | Senior Technical Consultant, Data | "Remote", India | 82% | https://jobs.lever.co/thinkahead/34c87239-1673-490a-ae90-eee5053dfb04 | Lever (employer) | 34c87239 | 2026-12-24 | 8–12+ yrs; accepts Databricks, Fabric or Snowflake on Azure. Consulting experience is required and not explicit on the resume. Posted 2026-09-18 |
| 3 | AHEAD | Senior Technical Consultant, Data (Snowflake) | "Remote", India | 76% | https://jobs.lever.co/thinkahead/972a6f45-69e1-4c22-8c8a-de52d153fc34 | Lever (employer) | 972a6f45 | 2026-12-24 | Posted 2026-12-17. Snowflake on Azure, ADF, Power BI/DAX. Probably the unnamed Jobgether role b84be4dd: apply through one route only |
| 4 | dentsu | Azure Data Engineer (SQL, PySpark, Databricks) | "Location: Remote", listed Bengaluru | 80% | https://www.linkedin.com/jobs/view/4499337810 | LinkedIn, employer site | 4499337810 | 2026-12-24 | Hours 6 pm–3 am IST, immediate joining, 5–7 yrs. Dimensional modelling; Unity Catalog is preferred and not on the resume |
| 5 | cmsMinds | Azure Databricks Data Engineer | "Location: Remote", India | 80% | https://www.linkedin.com/jobs/view/4503585609 | LinkedIn | 4503585609 | 2026-12-24 | "Contract / Full-time", project of 2+ months, 4 pm–1 am IST. Short engagement |
| 6 | Ruvira Offshore | Snowflake Data Engineer | "India, Remote" | 65% | https://www.linkedin.com/jobs/view/4504650281 | LinkedIn | 4504650281 | 2026-12-24 | dbt, SQL, Tableau; wants sales/marketing dashboards. 195 applicants |

### Status changes
- Wisdom Square Senior Fabric DE (4502119977): no longer accepting applications.
- Still open: Lingaro (4494346184), Karat (8987809002), Smartsheet Staff (8204366), Bidgely (019160f2), Supabase FinOps (73ddf93b, weak fit).
- BairesDev PySpark & Azure and Miratech Senior DE: re-posted in more Indian cities under new IDs. Same ads as tracked on 2026-12-23, not new roles.

### REJECTED this run
- AHEAD Technical Consultant (eaa2f0bf): lower level than the two above. AHEAD Senior/Technical Consultant (1271f9bf, remote, Gurugram): mixed level, also needs Redshift and Hadoop.
- CodeRound AI Lead DE (4505694909): "up to 60 LPA" only, on-site, streaming/Kafka.
- Datacolor BI & Governance Manager (4505406296, remote India): Qlikview migration, Power Apps and governance, not data engineering.
- UnifyCX Data DevOps (4505196074): remote, but AWS/Trino/Dagster DevOps.
- Aptita Lead DE (4505161358): Snowflake/AWS/Terraform; remote only a "possibility".
- VRINDA (4504670337): ₹10 L. Indeed remote listings with stated pay: highest maximum was ₹26 L.
- Persistent, Dow, Accelleron, Nationwide, Astellas, DHL, HackerRank: hybrid or on-site.
- EnerMech (4505941764): UK remote only. BairesDev Databricks/Azure ads in Latin America: not posted for India. Mutt Data: Latin America. Twilio (Ireland), Affirm (Spain, Poland), Twoday (Finland): not India.

### Summary
Found 501 on LinkedIn · Confirmed qualifying 0 · Applied 0 · New to review 6 · Highest new match 88% (indigoChart) · Highest compensation: none stated on an eligible role.
