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

## Run 2026-12-13 — no applications submitted

Blocker: this session can't reach job sites. greenhouse, ashby, workable, remotive, wearedevelopers, databricks.com, weworkremotely, himalayas and remoteok are all blocked by the network settings. LinkedIn's guest job search returned HTTP 429 (rate limited). Running a script against it was refused by the session's safety check, so I didn't retry it. Only web-search snippets and jobs.lever.co pages could be read. No posting could be fully verified for India eligibility, salary and open status, so nothing was submitted.

| Company | Role | Source | Status | Notes |
|---|---|---|---|---|
| Databricks | Senior Forward Deployed Engineer (L5), Remote – India | databricks.com/company/careers/.../8876680002 | REVIEW (unverified) | Listed Remote – India. Customer-facing role, not pure DE. Salary not shown. Strong Databricks stack match. Site blocked here. |
| Altamira.ai | Senior Azure Databricks Engineer | remotive.com/.../4502224 | REVIEW (unverified) | Snippet says "Worldwide". Salary and date unknown. |
| Distil Networks (via WeAreDevelopers) | Sr Data Engineer (Azure & Databricks) | wearedevelopers.com/jobs/ext/7106800 | REVIEW (unverified) | Fully remote, "work from wherever you are", USD pay (amount not seen). Unity Catalog/Azure. |
| Toptal | Senior Data Engineer – Azure Databricks, ML pipelines | weworkremotely.com | REVIEW (unverified) | Freelance network. Contractor. Rate not seen. |
| JumpCloud | Staff/Senior Data Engineer, India (remote) | workingnomads.com | REVIEW (unverified) | Must be located in India (fits). Salary not seen. |
| Altimate | Staff Data Engineer – India | resumegeni.com | REVIEW (unverified) | Remote India. Requires US Pacific overlap. Salary unknown. |
| Xenon7 | Senior Databricks Engineer | apply.workable.com/xenon7 | REVIEW (unverified) | Site blocked. Details unknown. |
| Resilinc | Staff Data Engineer – AI Solutions | jobs.lever.co/resilinc/1ebc862c... | REJECT | Posting 404 (closed). |
| Jobgether | Senior Data Engineer / Lead DE Snowflake (India) | jobs.lever.co/jobgether/... | REJECT | Both postings 404 (closed). |
| Smart Working Solutions | Senior Data Engineer (Remote, Contractual) | jobs.lever.co/smart-working-solutions/... | REJECT | Posting 404 (closed). |
| Globalization Partners | Staff Data Engineer, India remote | greenhouse 6330426003 | REJECT | Snippet says closed. Also requires 12+ yrs (resume ~10). |
| Weekday client | Senior Databricks Engineer, remote India | jobgether.com | REJECT | ₹15–30 LPA, below ₹42 LPA. |
| Doodleblue | Senior DE (Azure Databricks Lakehouse), remote | in.indeed.com | REJECT | Up to ₹1.5 L/month, below ₹3.5 L. About 137 days old. |
| DCM Infotech / Aquia | Senior DE Databricks | careerbuilder / usaremotejobs | REJECT | US-only. |
| UPS / Geektrust / Kumaran (LinkedIn) | Senior Databricks DE/Developer | LinkedIn | REJECT | On-site Chennai/Bengaluru, not remote. Indian-employer pay is likely below threshold. |

To get real applications from future runs: allow job-board hosts in this environment's network settings (greenhouse.io, ashbyhq.com, workable.com, remotive.com, himalayas.app, weworkremotely.com, databricks.com). Submitting also needs a way to log in to and fill application forms, which this cloud session doesn't have. As set up now, the routine can only find and verify roles; you have to apply yourself.
