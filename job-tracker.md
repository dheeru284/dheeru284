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

## Run 2026-12-21: no applications submitted, 9 roles need review

**Why nothing was submitted:** every verified role applies through LinkedIn sign-in or the employer's ATS (Workday/Greenhouse), which needs an account and password. The routine forbids handling passwords without your approval. None of the postings shows a salary either, so none can be shown to clear ₹42 L/yr. Under the rules that makes every one of them REVIEW, not APPLY.
**Network this run:** linkedin.com and job-boards.greenhouse.io were reachable. The other hosts (builtin, indeed, remotive, databricks.com, greenhouse API, workable, himalayas, FX APIs) were blocked by the proxy.
**Method:** I ran LinkedIn guest searches filtered to remote, India, posted in the last 14 days, for 8 title variants. That returned 167 unique postings, and I read the full description of the 33 most relevant.

### REVIEW: India-remote confirmed or tagged, salary not posted (ranked)
| # | Company | Role | Remote evidence | Match | Job URL | Notes |
|---|---|---|---|---:|---|---|
| 1 | EnerMech | Senior Data Engineer – Azure Databricks Platform | LinkedIn remote tag (body silent) | 85% | linkedin.com/jobs/view/4503979903 | 6+ yrs, 3+ yrs Azure Databricks, Azure DevOps CI/CD; Terraform is a gap. Posted 2026-12-18 |
| 2 | Basware | Senior Data Engineer — Enterprise Data Platform | LinkedIn remote tag (listed Chandigarh) | 82% | linkedin.com/jobs/view/4423913467 | Databricks/Unity Catalog, ADF, ADLS, Spark; Terraform/IaC is a gap. Check whether it is truly remote |
| 3 | Procore Technologies | Staff Data Engineer, Data Platform Engineering | "Bengaluru office or remotely within India" ✅ | 72% | linkedin.com/jobs/view/4503479214 | Databricks/Snowflake/dbt/Airflow/AWS/Terraform; 8+ yrs plus tech leadership. Staff-level pay is usually above threshold (not posted) |
| 4 | ServiceTitan | Staff Data Engineer (2 reqs: 4502602235, 4498713961) | "Based in India", remote tag ✅ | 68% | linkedin.com/jobs/view/4502602235 | Snowflake/dbt/Spark/Kafka; leans Java/Scala. 8+ yrs, 3+ yrs as architecture lead |
| 5 | ServiceTitan | Senior Data Engineer | remote tag | 70% | linkedin.com/jobs/view/4502606040 | Same stack as #4, 5+ yrs. Pay may be under ₹42 L at Senior level |
| 6 | JumpCloud | Staff Data Engineer, India | "This role is remote in the country of India" ✅ | 65% | linkedin.com/jobs/view/4492634135 | Snowflake/Kafka/Airflow/Iceberg, 10–12 yrs; Kafka and Airflow are weak spots |
| 7 | Kitopi (UAE) | Senior Data Engineer | "remote… candidates must be based in India" ✅ | ~70% | linkedin.com/jobs/view/4458890313 | Dubai food-tech unicorn. Stack not fully parsed; pay unknown, so may be borderline |
| 8 | Smartsheet | Staff Engineer – Databricks | remote tag | ~75% | linkedin.com/jobs/view/4465587250 | Databricks platform architecture. Confirm remote terms |
| 9 | Canonical | Python & Kubernetes Software Engineer – Data/Workflows/AI-ML | "Home based – Worldwide" | 55% | job-boards.greenhouse.io/canonical/jobs/5703396 | Kubernetes gap. Form forbids AI-written answers, so you must write it yourself; requires 2–4 trips a year |

### REJECTED this run (from the 33 read)
- Zillow Sr Analytics Engineer: office role, 80–100% in office.
- DriveWealth: Hyderabad hybrid only.
- BitGo: onsite Monday to Friday.
- Sumo Logic: Noida hybrid.
- FloQast Staff DE: based in Pune.
- Commonwealth Bank Senior/Staff: Bangalore office.
- Applied Systems Staff DE: needs 3+ yrs GCP/BigQuery, a major stack mismatch.
- Wolters Kluwer Lead DE: Chennai, office not confirmed. Strong Fabric/ADF match, so re-check if it turns out remote.
- Novo Nordisk Sr DE/Architect (Databricks+Fabric): Bengaluru GBS, likely office. Excellent stack match, so check.
- Forbes Advisor and Jobgether Lead DE: need 2+ yrs of people management, which the resume does not show.
- Okta, Autodesk, ASAPP, Sahaj, GreyOrange, Avathon, Experity, Zocdoc, Warner Music: remote status not stated and/or AWS/Kafka/Scala-heavy stacks. Not prioritised.
- Most remaining LinkedIn results were Indian IT services firms (TCS, Infosys, UST, EXL, YASH…), usually office-based and below ₹42 L.
- Earlier tracker items: Resilinc and dbt Labs postings now 404, closed. YipitData India-remote board has no data roles now.
- Canonical Engineering Manager – Data Platform: needs people management.

### Next steps for you
1. Open #1–#3 while signed in to LinkedIn, or on the employers' ATS, and apply. I recommend these three first.
2. Approve saving an ATS account/password, or applying through your signed-in LinkedIn session, if future runs should submit for you.
3. Allow builtin.com, indeed.com, remotive.com, databricks.com, boards-api.greenhouse.io and api.lever.co in the environment network settings. That would widen the search and let runs check salary data.
