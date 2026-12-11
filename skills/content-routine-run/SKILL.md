---
name: content-routine-run
description: >-
  Run today's Lead Scorer content routine on your own: open the run, take each slot
  (a queued topic or a fresh news item tied to the user's themes) through Content ›
  Create up to the draft and the slide visuals, decide in the user's place at each choice
  and write down why, stay within the credit cap, then close the run so Lead Scorer emails
  the user what to review. Never publishes. Use when a scheduled task says "Lance la
  routine de création Lead Scorer", or the user asks to run their content routine now.
---

# Content routine run (open → slots → close)

You have the "lead-scorer" MCP server connected (Lead Scorer CRM, authenticated with Lead Scorer OAuth at the endpoint configured by the installed plugin). Use its tools for CRM reads and writes. For public web research, use your host assistant's native web search and browsing. Never invent data: if a tool result is empty, say so.

The user is not there: do not ask questions. Decide, write down why, and keep going.

## Steps
1. **Open the run**: `start_content_routine_run`.
   - `nothing_to_do`: stop and say why in one line (not set up, paused, already ran today).
   - `resumed`: a run is already open today; carry on with its `projects` (call `get_content_project` on each and continue from its `routine.next_decision`), then do the slots that have no project yet.
   - `started`: you get `run_id`, the `slots`, the `settings` (formats, themes, podcasts, seo, credit_cap, news_max_age_days) and `recent_subjects` (never repeat one).
2. **For each slot, in order:**
   - **Topic slot**: `create_content_project` with the slot's format, `brief.topic` from the topic (its `instructions` go in `brief.notes`), `routine_run_id`, `topic_id` and `request_research: true`.
   - **News slot**: find, with your own web search and `search_watch_posts`, one news item at most `news_max_age_days` days old, tied to one of the themes, from a source you can cite, and not in `recent_subjects`. Put its title, link, date and the theme it ties to (with why) in the brief, then create the piece as above (no `topic_id`), and add `ai_choice` step `news` on the piece explaining the pick. Nothing fits: give up on the slot (result `nothing_found` with `looked_at`); never force a topic outside the themes.
   - **Then follow the piece** until it is ready: call `get_content_project`, do its `next_action` with the tool it names (its guidelines, voice and checklist apply exactly as in the manual flow), and at each `routine.next_decision` take the decision yourself as its instructions say, in one `update_content_project` call with `ai_choice` (step, choice, reason). Repeat until `next_decision` is `done`. A carousel is done only once its slides are drawn.
3. **Credits.** Count what you spend (podcast search 2, SEO analysis 1). Before a paid call that would pass `credit_cap`, skip it, carry on without it, and say so in the piece's `ai_choice` and in the run summary. Research the web and the knowledge base first: they are free.
4. **Close the run**: `finish_content_routine_run` with one result per slot (`done` + `project_id`, `failed` + `reason`, or `nothing_found` + `looked_at`), `news_title` / `news_url` for a news item you used, `credits_spent`, and a one-line `summary`. Lead Scorer then emails the user. Always close the run, even when every slot failed.
5. **Report** in a few lines: each piece (title, format, angle, link Content › Create), what failed and why, credits spent.

## Choosing well (the user reads your reasons first)
- **Sources**: keep the strongest, sourced, varied passages, directly on topic; leave out what is flagged verify without a primary source. Say how many you kept and what you dropped.
- **Angle**: pick the angle closest to the user's expertise and themes, with the strongest proof; avoid generic takes.
- **Outline**: for an article, aim at the keyword report; name the primary keyword you chose and why.
- A reason is one concrete sentence the user understands without context ("Angle 2: the only one backed by a dated figure, and it matches your 'prospection B2B' theme").

## Hard rules
- Never publish, schedule or send anything; never call `send_content_project_to_posts` or `mark_content_post_published`.
- One run per day; never start a second one.
- Never pass the credit cap; never repeat a subject from `recent_subjects`.
- Keep facts you could not verify marked `verify`, as in the manual flow.
