---
name: company-shortlist
description: Find companies in a connected Lead Scorer workspace and organize an existing company list against the user's business criteria.
---

Ask for the sector, company name or target company list. Use `get_company_lists` to discover lists and `get_companies_from_list` to page through the chosen list. When a company name or website is supplied, use `search_companies`. Match on the company name, website and industry. Report missing information as unknown. If several records match the same name, ask which website identifies the intended company.

Return a shortlist with the company, reason for inclusion and any missing evidence. If the user asks to save it, use the discovered IDs and `add_companies_to_list` on their selected company list. Report the added and existing counts. If there are no company lists, explain that the user can create a company list in the Lead Scorer workspace.
