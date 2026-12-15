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

## Run 2026-12-15 — 0 applications submitted, 3 need your input

Access this run: LinkedIn guest search, Greenhouse, Lever, Ashby pages reachable. Indeed, Google, Remotive, RemoteOK, WeWorkRemotely, Himalayas, Jobicy, FX-rate APIs blocked by the proxy. Some LinkedIn detail pages returned a bot challenge; re-fetching them was stopped by auto mode, so Zillow / Trimble / Kitopi / Sahaj / RWS details were not read.
Scanned: ~150 unique LinkedIn remote results (10 title variants x India/Worldwide/APAC, last 14 days) + ~140 company boards on Greenhouse/Ashby/Lever.
Why nothing was submitted: none of the India-eligible roles publish a salary, so the ₹42L/yr floor can't be confirmed (rule: don't invent salaries), and the best one (YipitData) asks questions the resume can't answer (employment gap since Jan '26, start date, LinkedIn URL, references).

### REVIEW — strong, India-remote confirmed on the posting

| Company | Role | Remote eligibility | Salary | Match | Job URL | Date found | Notes |
|---|---|---|---|---|---|---|---|
| YipitData | Senior Data Engineer – Global Team (India) | "Remote opportunity based in India" (IST hours, 1–2 days/wk US overlap) | Not listed; form asks "minimum required yearly salary (INR)" | 88% | https://job-boards.greenhouse.io/yipitdata/jobs/7064418 (Job ID 7064418) | 2026-12-15 | PySpark, SQL, Databricks, Delta, 6+ yrs — direct fit. First hire on team, could lead. Needs: gap explanation (since Jan '26), earliest start date, LinkedIn URL, reference acknowledgement, people-mgmt answer. Suggested salary answer: ₹42,00,000 (your stated floor) or higher if you prefer. Databricks years ≈ 5.8 (Apr '20–Jan '26) — answer the bucket honestly. |
| Paxos | Data Platform Engineer | "Remote - India" (team spans US + India) | Not listed | 70% | https://jobs.ashbyhq.com/paxos/f8cbcedf-5b3a-463c-82d1-0d80b9c34e42 | 2026-12-15 | Platform-ownership role; says Spark experience welcome. Their stack (Kafka, Kubernetes, Terraform, AWS, Snowflake) is mostly not on your resume. Paxos warns they only recruit via paxos.com / @paxos.com. |
| Supabase | FinOps Data Engineer | "Remote, Global — we hire globally" | Not listed in fetched text | 55% | https://jobs.ashbyhq.com/supabase/73ddf93b-fe0c-455d-ba27-cdde0d3fb94f | 2026-12-15 | Needs strong AWS + GCP billing, BigQuery, Terraform, Lambda, FinOps. dbt/SQL/modeling fit; cloud stack doesn't. Only if you want a stretch. |

### REJECTED (short reason)
- BitGo — Data Engineer E3, India EDC: office-based "India Engineering Development Center", heavy Kafka/Airflow/Iceberg/AWS requirements not on resume.
- Smartsheet — Staff Engineer, Databricks (Bangalore): location-only, not stated remote; needs Terraform/K8s/AWS/GCP.
- HackerRank — Lead Data Engineer: hybrid Bangalore.
- Metropolis — Senior Analytics Engineer (Bengaluru): office 4 days/week.
- Kake — Senior Data Engineer (Analyst/Scientist), remote India, USD pay: no salary figure; contractor network; not verified further (LinkedIn detail fetch blocked).
- Okta Staff Data Platform / Atlassian Sr SE Data Platform / Autodesk Principal DE / UKG / G2 (Bengaluru): India-based, no salary; Atlassian allows home working within India — worth a look if you accept unlisted pay, but not remote-from-anywhere roles.
- Canonical — Data Infrastructure roles: "Home based – EMEA" (India not included); EM Data Platform is worldwide but a manager role.
- OKX data roles: on-site Singapore/Hong Kong. Plaid, OpenAI, Modal, Notion, Cribl, Alchemy: US on-site/hybrid. Twilio Staff DE: Remote-Ireland only. Mozilla: Remote-US only. ClickHouse: NL / US-remote only. GitLab: Director, US/Canada only.
- Indian services firms (EXL, UST, TCS, Infosys, Synechron, etc.): office-based, typical pay below ₹42L.
- Earlier entries (Mutt Data, Care Access): still rejected — not rechecked.

### Summary
Found ~290 listings scanned; 3 India-remote and relevant; 0 qualifying on confirmed pay; 0 applied; 3 review; rest rejected. Highest confirmed comp: none India-eligible. Highest match: YipitData 88%.
