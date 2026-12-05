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

## Run 2026-12-05: no applications submitted

**Blocker (same as Oct):** the session's egress proxy refuses Greenhouse, Lever, Ashby, Workable, RemoteOK, Remotive, Himalayas, BuiltIn, and exchange-rate APIs. That means no employer application page could be opened and nothing was submitted. I could read LinkedIn guest search (remote filter, India, last 7 days), Wellfound and freehire.
FX: ~₹96/USD, the latest dated rate I found (Jul 2026). Live rate not reachable. Threshold ₹42L/yr ≈ US$43.8k.
88 LinkedIn remote-India postings were scanned, and about 25 detail pages were read. Most LinkedIn "remote" tags turned out to be office or hybrid roles, and almost none list pay.

### REVIEW: worth your look (apply yourself or allow job sites in network settings)
| Company | Role | Remote eligibility | Salary | INR/yr | Match | Job URL | Notes |
|---|---|---|---|---|---|---|---|
| Atlassian | Senior Data Platform Engineer | "Choose where you work" (remote within India) | not listed | likely ≥₹42L (unverified) | ~65% | https://www.linkedin.com/jobs/view/4472711110 | 7+ yrs distributed systems / data eng. Leans software-engineering heavy; your resume is Azure/Databricks-centric. Best-quality lead. |
| Crewlia (staffing, client unnamed) | Member of Technical Staff, Data Engineering (Remote) | Tagged "India", but benefits are US-style (401k) | US$200–260k | ₹1.92–2.50 Cr | ~65% | https://www.linkedin.com/jobs/view/4498103893 (dup 4498143268) | Very likely US-only; employer unverified; LinkedIn Easy Apply. Treat with caution. |
| The Hackett Group | Senior Data Engineer, Remote India | Remote India (aggregator) | not seen | ? | ~80% | https://builtin.com/job/senior-data-engineer-remote-india/10867147 | Azure Databricks + Snowflake + SAP; Databricks/SnowPro certs "preferred". Salary unknown (Indian services firm, may be below ₹42L). |
| Object Edge | Senior Engineer, Data Engineering (Databricks), India | Remote India | not seen | ? | ~80% | https://himalayas.app/companies/object-edge/jobs/senior-engineer-data-engineering-databricks-india | 5+ yrs, 2 on Databricks. Salary unknown. |
| Baker Tilly US (BTVK Advisory) | Senior Data Engineer | LinkedIn remote tag, Bengaluru | not listed | ? | ~80% | https://www.linkedin.com/jobs/view/4433116707 | Databricks-heavy, 5–8 yrs; remote status needs confirming. |
| Billigence (carried over) | Senior Data Engineer (Azure Databricks), India Remote | Remote India | not seen | ? | ~85% | builtin / remotive listings | Still unverified since Oct. |

### REJECT
- EazyML, Senior Data Engineer (Wellfound, remote India, Fabric/Databricks): ₹17–40L, below ₹42L floor.
- DriveWealth, Staff Data Engineer: Hyderabad-only, not remote.
- Walmart Global Tech, Staff / Principal Data Engineer: office-based (Bangalore/Chennai). Principal also wants 12–16 yrs and Kafka/Java.
- HG Insights, Principal/Staff: Pune-based, 15+ yrs.
- Fivetran, Staff SWE: Bangalore hybrid, SWE role.
- Claidroid, Columbia Sportswear: hybrid in office.
- Thermo Fisher, Sr Data Platform Engineer: requires Databricks certification (not on resume).
- SonicWall, Senior Principal: 12+ yrs streaming architecture, heavy Kafka-type depth.
- Commonwealth Bank, Staff/Principal: Bangalore Manyata office.
- Anonymous "Remote_WFH_INDIA" (freehire/Shine): employer can't be verified.
- Indian IT-services remote listings (Persistent, CGI, Capco, Quess, UST, etc.): typically below ₹42L, no pay listed.

### Summary
Found ~95 · qualifying (verified) 0 · applied 0 · review 6 · rejected ~15 named (rest of the LinkedIn set not relevant or office-based).
Highest listed pay: Crewlia US$200–260k (eligibility doubtful). Highest match: Billigence / Hackett / Object Edge (~80–85%, salary unknown).
**To unblock applying:** allow greenhouse.io, lever.co, ashbyhq.com, workable.com, builtin.com, himalayas.app and remotive.com in the environment's network settings. Even then, submitting needs a browser and resume upload, so expect some forms (CAPTCHA/login) to still need you.
