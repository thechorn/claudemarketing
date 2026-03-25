---
name: mcp-campaign-coordinator
description: "Orchestrate full campaign launches across your connected MCP tools in one workflow: Klaviyo for email/SMS setup, Notion for project tracking, Slack for team notifications, Google Calendar for scheduling, and Gmail for stakeholder briefings. Use when launching a new campaign, planning a product release, coordinating a seasonal push, or kicking off a multi-channel marketing program. Requires at least one MCP tool connected."
license: MIT
origin: custom
author: Rebecca Rae Barton
author_url: https://github.com/thatrebeccarae
metadata:
  version: 1.0.0
  category: integrations
  domain: campaign-management
  updated: 2026-03-25
  tested: 2026-03-25
  tested_with: "Claude Code v2.1"
---

# MCP Campaign Coordinator

Orchestrate campaign launches across your connected marketing stack. One skill invocation to move a campaign from brief to fully set up across Klaviyo, Notion, Slack, Google Calendar, and Gmail — using your live MCP connections.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/mcp-campaign-coordinator ~/.claude/skills/
```

## Prerequisites

Connect at least one MCP tool. The skill works with whatever you have active:

| MCP Tool | What the skill does with it |
|----------|-----------------------------|
| **Klaviyo MCP** | Check audience sizes, review existing tags, create campaign scaffolding |
| **Notion MCP** | Create campaign project page, populate brief, update status database |
| **Slack MCP** | Post campaign brief to team channel, tag relevant stakeholders |
| **Google Calendar MCP** | Create campaign milestones: brief, review, launch, reporting dates |
| **Gmail MCP** | Draft stakeholder announcement email |
| **Canva MCP** | Create campaign creative folder, set up brand-aligned templates |

The more MCPs connected, the more gets automated. The skill gracefully skips tools not connected.

## What It Does

Given a campaign brief (or just a campaign idea), the coordinator:

1. **Gathers context** — checks relevant Klaviyo lists/segments, reviews Notion project space, looks at Calendar for conflicts
2. **Creates the launch scaffold** — sets up project tracking, schedules milestones, builds the campaign structure
3. **Activates your team** — posts brief to Slack, optionally drafts stakeholder email
4. **Returns a coordination summary** — what was created, what needs human review, what comes next

## Invocation

```
campaign coordinator: [campaign name or brief]

campaign coordinator: Summer Sale 2026 — 20% off sitewide, targeting VIP segment,
launch June 15, 3-email series + SMS

campaign coordinator (quick launch): Flash sale this Friday — 24hr, 15% off,
email our 30-day active segment

campaign coordinator (plan only): Q3 retention push — don't create anything yet,
just map out what needs to happen and when
```

## Modes

### Full Launch (default)
Creates everything across connected tools. Best when campaign is approved and ready to execute.

### Plan Only
Maps the full coordination plan without creating anything. Get a checklist of what will be created and confirm before executing. Use when campaign is still being approved.

### Quick Launch
Streamlined version for time-sensitive campaigns. Creates the essentials (Klaviyo structure + Slack notification) and skips detailed Notion documentation.

### Review Mode
Audits an existing campaign setup across tools. Checks for gaps: is it in Notion? Scheduled in Calendar? Team notified in Slack? Klaviyo configured?

## Workflow: Full Launch

```
Step 1 — Brief Intake
Extract: campaign name, goal, audience segment, channel mix, key dates, offer/hook

Step 2 — Context Check (read-only)
└── Klaviyo: check target segment size, review relevant existing flows for conflicts
└── Notion: check if project already exists, find campaign database
└── Calendar: check launch date for conflicts with other campaigns

Step 3 — Scaffold Creation
└── Notion: create campaign page (brief, timeline, status, assets checklist)
└── Calendar: create milestone events (brief locked, creative review, launch, report due)
└── Klaviyo: flag segments to use, tag campaign for tracking (manual setup noted)

Step 4 — Team Activation
└── Slack: post campaign brief with key dates and owner assignments
└── Gmail (optional): draft stakeholder announcement

Step 5 — Coordination Summary
Return: what was created, direct links, what needs human action, suggested next steps
```

## Output Format

```
## Campaign: [Name]
**Goal:** [objective]
**Launch:** [date]
**Audience:** [segment + size from Klaviyo]

## What Was Created
- [x] Notion: Campaign page created → [link]
- [x] Calendar: 4 milestone events added
- [x] Slack: Brief posted to #marketing-campaigns
- [ ] Klaviyo: Segment confirmed (24,847 contacts) — email series needs manual setup
- [ ] Gmail: Stakeholder draft saved — review before sending

## Key Dates
| Milestone | Date | Owner |
|-----------|------|-------|
| Brief locked | [date] | [you] |
| Creative review | [date] | Design |
| Launch | [date] | Email team |
| Report due | [date+7] | Analytics |

## Next Steps
1. Review and send the stakeholder email draft in Gmail
2. Build the email series in Klaviyo using the [segment name] segment
3. Upload creative assets to the Notion page
4. Confirm owner assignments in Slack thread
```

## Combining with Other Skills

The coordinator is a launch orchestrator, not a creative engine. Pair it with:

```
1. klaviyo-analyst    → audit target segment health before launch
2. email-composer     → write the actual campaign emails
3. copywriting-frameworks → generate subject lines and ad copy
4. social-media-strategy  → plan the social amplification
5. pro-deck-builder   → build a post-campaign results deck
6. utm-attribution-strategy → set up proper tracking before launch
```

## Example Chain

```
"Let's plan the July 4th sale campaign"

→ deep research: what are the best-performing sale email strategies for July 4th?
→ icp-research: confirm our summer buyer persona
→ email-composer: write 3-email series for the sale
→ mcp-campaign-coordinator: July 4th Sale — 25% off, VIP first-access June 30,
  public launch July 3, closes July 5
→ klaviyo-developer: build the flows
```

## Notes

- This skill reads from and writes to your connected MCP tools — review what will be created before confirming in full launch mode
- Klaviyo campaign and flow creation requires confirmation before execution
- Calendar events are created in your primary calendar — specify an alternate if needed
- The skill cannot publish Klaviyo campaigns — it sets up the structure; sending requires manual review in Klaviyo
