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

## Run 2026-12-17 — no applications submitted

Blocker (same as October): this session's network policy blocks job sites and ATS APIs (greenhouse.io, lever.co, ashbyhq.com, builtin.com, databricks.com, remotive.com, himalayas.app, remoteok.com and others), as well as FX-rate APIs. So no posting could be opened, checked as still open, or applied to. Everything below comes from search-engine snippets and is unverified. INR conversions use an assumed ~₹88/USD (not a live rate). Threshold: ₹42L/yr (≈ $48k/yr).

### REVIEW — worth your look (best first)

| # | Company | Role | Remote eligibility | Salary (as seen) | INR/yr (est.) | Match | Link | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | Databricks | Senior Forward Deployed Engineer (L5), also Staff FDE | Remote - India | not listed | unknown | ~70% | databricks.com/company/careers/professional-services-operations/senior-forward-deployed-engineer-sr-fde-l5-8876680002 | Strong Databricks fit. Customer-facing, ~20% travel. Some listings ask for a Databricks certification (not on resume), and Staff asks for 2+ yrs of GenAI/RAG work. Salary not listed; Databricks India pay is usually above your floor, but that is unconfirmed. |
| 2 | YipitData | Senior Data Engineer – Global Team (India) | Remote, India | ₹30–45L (dreamworkhq); one Greenhouse snippet showed a garbled INR range starting at "83,00,000" | ₹30–45L, possibly ₹83L+ | ~70% | job-boards.greenhouse.io/yipitdatajobs/jobs/7179707 | BORDERLINE: range overlaps your floor. Stack is Spark/Airflow/dbt/Snowflake (you have Spark, dbt and Snowflake; Airflow only from coursework). Read the Greenhouse page for the real range. |
| 3 | Billigence | Senior Data Engineer – Azure Databricks | Remote, India | not listed | unknown | ~90% | builtin.com/job/senior-data-engineer-azure-databricks/8738671 | Best stack match (Databricks, Delta Lake, Synapse migration, financial-services client). It is a 6-month contract, and the posting may date from March 2026, so it may be closed. Carried over from October. |
| 4 | Billigence | Senior Data Engineer (Azure/Apache Kafka) | Remote, India | not listed | unknown | ~65% | builtin.com/job/senior-data-engineer-azure-apache-kafka/8584050 | Kafka is central to this role and is not on your resume. |
| 5 | Dynatron Software | Sr. Analytics Engineer – Remote India | Remote, India | not listed | unknown | ~70% | portfoliojobs.llrpartners.com/companies/dynatron-software-2/jobs/85592600 | Stack is dbt plus Snowflake or Databricks. Posted Jul 2026, so it may be closed. |
| 6 | Zensar / Enable Data / Ness / AgileEngine / Aptus Data Labs | Senior Data Engineer (Databricks/Spark) | Remote, India | not listed | likely below ₹42L | ~75% | via remotive.com / jobgether | Good stack fit, but these are India services firms whose comparable roles list ₹15–40L. Apply only if they confirm pay at ₹42L or more. |

### REJECT

| Company | Role | Reason |
|---|---|---|
| Visa (Pismo) | Staff Data Engineer | "Worldwide" appears only on an aggregator. The official listings are São Paulo or US-remote ($131–210k US). |
| Inizio Partners | Senior Data Engineer – Databricks | US only ($160k). |
| EPAM | Lead Data Engineer (Databricks & Spark) | Americas/LatAm only. |
| Lumenalta | Lead Data Engineer – Databricks | Canada only. |
| BairesDev | Senior Spark Data Engineer | Colombia only. |
| Sparix Global | Senior Data Engineer (contractor) | India-only, but pay is shown as "140–150k per month", most likely INR (₹1.4L/mo). That is below the floor, and the employer couldn't be verified. |
| Opvia | Senior Analytics Engineer | ₹15–25L. |
| Weekday (client) | Senior Databricks Engineer | ₹15–30L. |
| XCentium | Senior Data Engineer – Fabric/Databricks | ₹15–30L. |
| Mutt Data, Care Access | (from October) | India not eligible. |

Market note: snippets put India-remote senior and lead Azure/Databricks roles mostly at ₹15–40L. Roles at ₹42L or more almost all come from product companies (Databricks, YipitData-type) or USD-paying employers, and very few of those are open to India.

To let future runs actually verify and apply: allow in the environment's network settings at least job-boards.greenhouse.io, boards-api.greenhouse.io, jobs.lever.co, api.lever.co, jobs.ashbyhq.com, api.ashbyhq.com, builtin.com, remotive.com and www.databricks.com. Submitting applications would also need a browser session logged into your accounts (LinkedIn etc.), which this cloud session doesn't have.
