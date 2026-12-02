---
name: product-scoring-rubric
description: Define a product and an ideal customer scoring rubric from business fit criteria supplied by the user.
---

Use `list_products` and identify the intended offering. Ask about the industry, size, buying need, disqualifiers and evidence the user can actually observe. Show the proposed criteria, weights totaling 100, a worked example using a fictional organization, and how to treat missing evidence.

If asked to store a new offering, use `create_product` with its name, description and target audience. To activate a rubric, confirm the product and that activation replaces any existing active rubric. Use `create_scoring_config` with the discovered product ID, a name and a flexible scoring prompt containing the agreed criteria. Report the resulting product and configuration IDs. A draft can be kept in the conversation until the user chooses to activate it.
