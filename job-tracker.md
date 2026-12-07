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

## Run 2026-12-07: 0 applications submitted, 3 to REVIEW

Network: job-board APIs (boards-api.greenhouse.io, api.lever.co, api.ashbyhq.com, remotive, remoteok, himalayas, FX APIs) are still blocked. The job-boards.greenhouse.io and jobs.lever.co HTML pages work, so I checked postings there directly. No application went in: none of the verified India-remote roles states a salary, and section 1 of the routine says not to invent one.

Every lead from the earlier run is now closed or 404: Resilinc x2, the Jobgether Lever postings, Oportun R14287/R12399, the Nearform India role, Twilio 5985775, Precision AQ Senior DE x2, and dbt Labs.

### REVIEW (verified open, India-remote, salary not stated)
| Company | Role | Remote eligibility | Salary | Match | Job URL | Notes |
|---|---|---|---|---|---|---|
| Jobgether partner (US healthcare-tech, infusion/medication services) | Senior Data Engineer | India only, 100% remote contractor, US East Coast hours | Not specified | ~80% | https://jobs.lever.co/jobgether/4580a943-de98-4496-8ef2-d5905953cadc | Stack matches the resume: Databricks/Snowflake, SQL Server/Oracle/Synapse, pipelines and dashboards. The Optum Housecalls work is healthcare experience. Contractor role because the employer has no Indian entity, so pay is probably in USD. Ask for the rate before applying. Applications go through Jobgether's data-processing notice. |
| Precision AQ (Precision Medicine Group) | Principal Data Engineer (Data Hub), Job 5995115004 | Remote, India | Not stated | ~65% | https://job-boards.greenhouse.io/precisionaq/jobs/5995115004 | 8+ yrs, IC principal role, no reports. Stack: Snowflake, dbt, Airflow/Dagster, Terraform, GitHub Actions, Redshift/S3. Resume covers Snowflake, dbt, SQL/Python and CI/CD. Terraform, IaC/GitOps and production Airflow are gaps. Also requires work authorization in the country of employment (India: yes). |
| Jobgether partner | Senior Microsoft Fabric Data Engineer (On Contract) | India; "remote or hybrid depending on project" | Not specified | ~70% | https://jobs.lever.co/jobgether/3553d7f7-2072-4987-9dda-825a881fe9ba | Strong Fabric/Azure/Spark/Delta fit. It requires the DP-700 Fabric certification (DP-203 preferred), and the resume lists no certifications, so do not claim one. Possible hybrid requirement. |

### REJECT
- Sumo Logic, Senior Data Engineer (Databricks), Noida: hybrid on-site, needs relocation. https://job-boards.greenhouse.io/sumologic/jobs/8353318
- HackerRank, Lead Data Engineer: hybrid Bangalore (no fully remote option).
- Jobgether, Big Data Engineer (India): INR 5–20 LPA, below threshold; also needs 4+ yrs of Cassandra.
- Jobgether, Fivetran Data Engineer (India): needs 2+ yrs of Fivetran (not on resume); mid-level 4–7 yrs.
- Jobgether, FBS Data Engineer (India): mid-level (4+ yrs), salary unspecified, remote/office mix.
- Weekday/Jobgether, Senior Fabric DE (INR 11–50 LPA): minimum is below ₹42L. Posting now closed.
- Opvia, Senior Analytics Engineer: up to 25 LPA.
- Discord Sr DE Ads / Staff DE, Reddit Analytics Engineer, GitLab analytics roles, Spotify, Nearform UK/Italy, Mutt Data (LatAm), Nium (Mumbai on-site): India not eligible.
- Canonical "Home based - Worldwide" data/K8s roles: they are software engineering or manager roles rather than data engineering, so they're a weak match. Not pursued.
