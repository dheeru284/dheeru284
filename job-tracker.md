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

## Run 2026-12-04 — 0 applications submitted, 8 to review

**Why nothing was submitted:** none of the India-remote roles found advertise a salary at or above ₹42 lakh/yr. The rules make salary a hard requirement, so these are REVIEW, not APPLY. Network access was also narrower than on 2026-10-07: the Greenhouse/Lever/Ashby APIs, remotive, remoteok, himalayas, jobicy, paxos.com and phdata.io were blocked or would not resolve. LinkedIn guest search, job-boards.greenhouse.io and jobs.lever.co pages could be read.

Searched LinkedIn (remote filter, last 14 days) with 7 title variations across India, Worldwide and Asia-Pacific (181 unique postings), plus web searches for worldwide, APAC and Fabric/Databricks remote roles. Match scores are judged against the resume (Azure, Databricks, Spark, ADF, Synapse, Fabric, SQL, Python, dbt, Snowflake; no Go, Kafka, Flink, Terraform or Kubernetes listed).

### REVIEW: India-remote, salary not advertised or below threshold

| # | Company | Role | Remote eligibility | Salary | Match | Job URL | Notes / blocker |
|---|---|---|---|---|---:|---|---|
| 1 | Wolters Kluwer | Senior Data Engineer (6+ yrs MS Fabric, Azure, ADF) | LinkedIn "remote", Chennai; not verified | not listed | ~85% (if remote) | https://www.linkedin.com/jobs/view/4485454777 | Closest stack match. Description would not load, so remote status and pay are unconfirmed. |
| 2 | Jobgether (partner) / Weekday | Senior Data Engineer / Microsoft Fabric Engineer (Immediate Joiner) | Remote, India | INR 11–50 LPA | ~85% | https://jobs.lever.co/jobgether/6b0c5357-fdda-4b44-b71e-e26353b72323 | BORDERLINE: the minimum is below ₹42L and the maximum is above it. Intermediary listing (also on Bayt). "Immediate joiner." |
| 3 | Precision Medicine Group (Precision AQ) | Principal Data Engineer | LinkedIn "remote", Bengaluru | not listed | ~70% | https://www.linkedin.com/jobs/view/4439145474 | Azure/AWS, Snowflake, dbt, Airflow, Terraform, IaC. Not a people-manager role. |
| 4 | Flexera | Staff Data Engineer | LinkedIn "remote", India | not listed | ~65–70% | https://www.linkedin.com/jobs/view/4478106039 | Databricks-expert lakehouse role, but also heavy on Python APIs (FastAPI), PostgreSQL, Terraform and GitHub Actions. |
| 5 | JumpCloud | Staff Data Engineer, India | Confirmed: remote within India | not listed | ~65% | https://jobs.lever.co/jumpcloud/60f9796e-9f63-416e-8c7b-8e16cd2ee3dc | 10–12 yrs fits. Python + **Golang marked must-have** (not on resume). Kafka/Airflow/Snowflake. |
| 6 | Paxos | Data Platform Engineer | LinkedIn "remote", India; team across US/India time zones | not listed | ~60% | https://www.linkedin.com/jobs/view/4444486318 | AWS, Kafka, Kubernetes, Terraform, Snowflake, dbt. Spark experience is welcome. Apply only via paxos.com/careers (blocked here). |
| 7 | Atlassian | Senior Data Platform Engineer | Work-from-anywhere in a country with an Atlassian entity (India yes) | not listed | ~60% | https://www.linkedin.com/jobs/view/4472711110 | Flink streaming and StarRocks, 7+ yrs. Stack gap. |
| 8 | phData | Lead Data Engineer (India) | Remote-first, India | not listed | ~70% | (via jobera/workingnomads aggregators) | Posted 2026-05-13, possibly stale. phdata.io blocked; not verified. |

### REJECTED (examples)
- Below salary threshold: Weekday Sr DE (₹20–40L), Weekday Sr Databricks (₹15–30L), NewVison Azure Databricks (12–25L), Sparix contract (~₹1.4–1.5L/mo).
- Office or hybrid, not remote: Thermo Fisher Sr Data Platform Eng (office), Walmart Staff DE (office), Commonwealth Bank Staff/Sr DE (Manyata office), Datavail Sr Azure DE (hybrid), BlackRock Lead DE (4 days in office), Persistent (hybrid).
- Closed: G-P Staff Data Engineer (Greenhouse 6330426003 redirects to the board), Resilinc Staff DE – AI Solutions (Lever 404).
- India not eligible (role tied to another country): Smart Working (Pakistan req), Gallagher (Sri Lanka), plus roles located in AU, UK, US, CA, SG, FR, DE, PL, FI and SE that appeared under the remote filter.
