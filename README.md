# PeopleSearch.im Plugin for Dify

Give your Dify agents and workflows B2B people search, LinkedIn enrichment, and live SMTP-verified work email lookups via [PeopleSearch.im](https://peoplesearch.im).

- **Independently benchmarked:** 92/100 accuracy on Datacircle (#1 among plain-English people search APIs).
- **Pay-as-you-go:** 10 free credits on signup; credit packs from $5 with no subscription. Lookups that find nothing are refunded automatically.
- **Source repository:** https://github.com/founden-bot/peoplesearch-dify-plugin
- **Developer docs & API keys:** https://peoplesearch.im/developers

## Setup

1. Create a free account at https://peoplesearch.im and generate an API key (`sk_sift_...`) at https://peoplesearch.im/developers#api-keys.
2. In Dify, open **Plugins -> PeopleSearch.im -> Authorize** and paste your API key.
3. Dify validates the key automatically against `GET https://peoplesearch.im/api/v1/credits` (free, 0 credits).

## Tools included

| Tool | Endpoint | Description |
| --- | --- | --- |
| `find_people` | `POST /api/v1/deliver` | Search professionals in plain English (e.g. "Heads of Sales at Series B SaaS in New York") and return up to 25 full profiles, optionally with live SMTP-verified work emails. |
| `find_work_email` | `POST /api/v1/tools` (`work-email-finder`) | Find and verify a professional work email from first name, last name, and company name or domain. |
| `find_linkedin_email` | `POST /api/v1/tools` (`linkedin-email-finder`) | Find a person's verified work email and current role from their LinkedIn profile URL. |
| `verify_email` | `POST /api/v1/tools` (`email-verifier`) | Check whether an email address is deliverable before sending. |
| `lookup_company` | `POST /api/v1/tools` (`company-lookup`) | Retrieve structured company firmographics from a LinkedIn company URL. |

## Network access

This plugin connects exclusively to `https://peoplesearch.im` over HTTPS.
