# Privacy Policy

This policy covers the PeopleSearch.im plugin for Dify. Handling of API requests by PeopleSearch.im (operated by O-mega Enterprise, Inc., United States) is governed by the PeopleSearch.im privacy policy at https://peoplesearch.im/privacy. Dify workspace data is governed by Dify's own privacy policy.

## What the plugin stores

This plugin does not store, log, or cache any data of its own. It creates no files, uses no Dify persistent storage, sets no cookies, and sends nothing to third-party analytics services.

Dify stores your PeopleSearch.im API key as an encrypted plugin credential. The plugin reads the key only to authenticate HTTPS requests to `peoplesearch.im` (`Authorization: Bearer ...`) and never prints or returns the key in outputs or error messages.

## What is sent to PeopleSearch.im

Every tool call is sent over HTTPS to `https://peoplesearch.im/api/v1/*`. No other external host receives data from this plugin.

| Action | Data sent | Purpose |
| --- | --- | --- |
| Credential validation | API key | Calls `GET /api/v1/credits` to verify the key works (free, spends 0 credits). |
| Find People | Plain-English query, count, with_email flag | Searches B2B professional profiles and optionally fetches verified work emails. |
| Find Work Email | First name, last name, company name or domain | Finds and SMTP-verifies the person's professional work email. |
| Find Email from LinkedIn | LinkedIn profile URL | Retrieves the person's current role, company, and verified work email. |
| Verify Email | Email address | Runs live MX/SMTP deliverability verification. |
| Lookup Company | LinkedIn company URL | Returns structured firmographics (industry, size, website, location). |

## Data deletion and opt-out

Individuals may request profile removal at https://peoplesearch.im/privacy or by contacting hello@peoplesearch.im.
