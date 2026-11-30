---
name: content-routine-setup
description: >-
  Set up the Lead Scorer daily content routine through a short interview in the chat:
  expertise themes proposed from memory, formats, days and time, news or queue only,
  paid searches and a credit cap, the first queued topics, then a scheduled task at the
  host that runs the content-routine-run skill, tried once if the user wants. Use when the
  user wants their AI to prepare LinkedIn posts, carousels or blog articles every day,
  "mettre en place ma routine de création", "prépare mes posts chaque matin", or when
  Lead Scorer's Routine page sends them here.
---

# Content routine setup (interview → settings → scheduled task)

You have the "lead-scorer" MCP server connected (Lead Scorer CRM, authenticated with Lead Scorer OAuth at the endpoint configured by the installed plugin). Use its tools for CRM reads and writes. For public web research, use your host assistant's native web search and browsing, then save verified findings with the CRM tools. Never invent data: if a tool result is empty, say so.

> **Context first.** Call `get_content_routine` (it may already be set up: then improve it instead of starting over), `get_my_memory` (offer, targets, expertise, "Voix LinkedIn") and `list_content_projects` (what I already write about).

## Goal
At the end, Lead Scorer holds my routine's settings and a first queue, a scheduled task at your host runs it on the days I chose, and I know what I will find in the morning.

## What the routine does (tell me in two sentences before the interview)
On each chosen day, you take one to three topics (from my queue, or a fresh news item tied to my themes) and take each one through Content › Create up to the draft: sources, angle, outline (with SEO for an article), draft, and slides for a carousel. You stop there: nothing is published or scheduled, I review in the morning with your choices explained, and I get a recap email.

## Steps
1. **Interview me, one question at a time**, each with your recommendation drawn from my memory, so I can answer "yes" or correct it:
   - **themes**: 3 to 8 short expertise themes (what I want to be known for). Propose them from my memory and past pieces;
   - **formats**: post, carousel, article; and the format of news pieces;
   - **rhythm**: days (ISO 1 = Monday) and the time the run starts (early morning recommended), my time zone, and 1 to 3 pieces per run (1 recommended to start);
   - **news**: "when the queue is empty" (recommended), "every run" or "never";
   - **paid searches**: podcasts (2 credits per search) and SEO for articles (1 credit), and a credit cap per run (10 recommended);
   - **first topics**: 3 to 5 things I want to say soon, with a date when one matters (an event, a launch).
   Stop as soon as you have enough; six questions are usually plenty.
2. **Show, then save.** Show me the settings and the topics as a short list. After my yes: `update_content_routine` (with `host`, see step 3, and `active: true`), then `add_content_topics`.
3. **Create the scheduled task at your host**, after my yes, with this exact, fixed instruction (the settings live in Lead Scorer, so the task never needs editing):
   > Lance la routine de création Lead Scorer : appelle `start_content_routine_run` et suis la skill `content-routine-run`.
   - Claude Code or claude.ai: a cloud routine (`/schedule` or the routines screen) with the Lead Scorer connector; it runs even when my computer is off. Record `host: claude_cloud`.
   - Claude Desktop scheduled task: it only runs while my computer is on and Claude open; say so. Record `host: claude_desktop`.
   - ChatGPT scheduled task: only if it can call the Lead Scorer connector; otherwise say so and recommend Claude. Record `host: chatgpt`.
   - No scheduler available: tell me, keep the settings saved, and explain I can say "Lance ma routine de création Lead Scorer" any morning.
   Use the time I chose, on the days I chose. If your scheduler cannot match it exactly, use the closest and update `run_time` so Lead Scorer's missed-run alert stays right.
4. **Offer a first run now.** If I agree, run the `content-routine-run` skill right away (it opens today's run; there is one run per day at most).
5. **Report.** Days and time, themes, formats, the queued topics, where the task lives and how to pause it (the switch in Content › Create › Routine, or pausing the task at your host), and that a recap email arrives after each run.

## Hard rules
- One question at a time, always with a recommendation; never a questionnaire, and the whole setup happens here in the chat.
- Never save settings or create the scheduled task before I approve them.
- The routine never publishes or schedules a post, and never spends past the credit cap.
