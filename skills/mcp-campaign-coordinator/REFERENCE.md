# MCP Campaign Coordinator — Reference

## Skills + MCP: The Pattern

This skill demonstrates the **Skills + MCP orchestration pattern** taught in Anthropic's Agent Skills course. Skills provide the workflow logic; MCP provides the live connections. Together they create a "one prompt → multi-system action" pattern.

```
User prompt
    ↓
Skill activates (workflow logic from SKILL.md)
    ↓
MCP connections execute (live reads + writes)
    ↓
Structured output + confirmation
```

### Why this matters vs. manual coordination

Without this skill, launching a campaign across 5 tools means:
- Tab-switching to Notion to create a project page
- Typing up a Slack message manually
- Going to Google Calendar to add dates
- Logging into Klaviyo to check segments
- Writing a stakeholder email from scratch

With the skill + MCP: one natural language prompt handles all of it in sequence, with your live data (real segment sizes, actual calendar availability, existing Notion structure).

---

## MCP Tool Capabilities by Integration

### Klaviyo MCP
**Read operations (safe, no confirmation needed):**
- `klaviyo_get_lists` — list all email lists with subscriber counts
- `klaviyo_get_segments` — list segments with estimated sizes
- `klaviyo_get_campaigns` — review existing campaigns for conflicts/patterns
- `klaviyo_get_flows` — check for active flows targeting the same audience
- `klaviyo_get_metrics` — pull key performance metrics for context
- `klaviyo_get_profiles` — look up specific contact data if needed

**Write operations (require confirmation):**
- `klaviyo_create_campaign` — create campaign scaffold (does not send)
- `klaviyo_create_email_template` — build template structure
- `klaviyo_subscribe_profile_to_marketing` — add contacts to lists

**What Klaviyo MCP cannot do:**
- Send campaigns (must be scheduled/sent in Klaviyo UI)
- Publish flows (requires UI review)
- Access billing/account settings

### Notion MCP
**Read operations:**
- `notion-search` — find existing project pages, campaign databases
- `notion-fetch` — read existing page content

**Write operations (require confirmation):**
- `notion-create-pages` — create campaign project page
- `notion-update-page` — update campaign status, add notes
- `notion-create-database` — create a new campaign tracking database (if none exists)

**Recommended Notion structure for campaigns:**
```
Marketing Campaigns Database
├── Properties: Name, Status, Launch Date, Channel, Owner, Notion Link
├── Views: Calendar View (by launch date), Kanban (by status)
└── Campaign Page Template:
    ├── Brief (goal, audience, offer, channels)
    ├── Timeline (milestones table)
    ├── Assets Checklist
    ├── Copy (email subjects, ad copy, social captions)
    └── Results (post-launch metrics)
```

### Slack MCP
**Read operations:**
- `slack_search_channels` — find the right channel to post to
- `slack_read_channel` — check recent messages for context

**Write operations (require confirmation):**
- `slack_send_message` — post campaign brief to channel
- `slack_schedule_message` — schedule a launch-day reminder
- `slack_send_message_draft` — create draft for review before sending

**Recommended Slack channels for campaigns:**
- `#marketing-campaigns` — full team visibility
- `#design-requests` — if creative brief needs to go to design
- `#growth` — for performance/revenue-focused teams
- Direct message to campaign owner — for assignment confirmation

### Google Calendar MCP
**Read operations:**
- `gcal_list_events` — check for date conflicts
- `gcal_find_my_free_time` — find availability for campaign review meetings
- `gcal_list_calendars` — identify which calendar to use

**Write operations (require confirmation):**
- `gcal_create_event` — create milestone events
- `gcal_update_event` — modify existing milestone

**Standard campaign milestone events to create:**
| Event | Timing | Description |
|-------|--------|-------------|
| Campaign Brief Locked | Launch - 14 days | All creative briefs approved |
| Creative Review | Launch - 7 days | Design assets reviewed |
| Copy Final | Launch - 5 days | All email/ad copy approved |
| Tech QA | Launch - 2 days | Links, tracking, flows tested |
| Launch Day | Launch date | Campaign goes live |
| Mid-Campaign Check | Launch + 3 days | Early metrics review |
| Campaign Wrap | Launch + campaign length | Final day |
| Results Report Due | Launch + 7 days | Post-campaign analysis |

### Gmail MCP
**Read operations:**
- `gmail_search_messages` — find previous campaign announcements as templates
- `gmail_read_message` — read existing emails for context

**Write operations (require confirmation):**
- `gmail_create_draft` — draft stakeholder announcement

**Standard stakeholder email template:**
```
Subject: [Campaign Name] — Launching [Date]

Hi [name],

Quick brief on the [Campaign Name] campaign we're launching [date]:

Goal: [1 sentence]
Audience: [segment, size]
Offer: [what we're promoting]
Channels: [email, SMS, paid, organic]
Duration: [start] to [end]

Key dates:
- Creative review: [date]
- Launch: [date]
- Results readout: [date]

Notion page (brief + assets): [link]

Let me know if you have any questions before [brief deadline date].

[Your name]
```

---

## Campaign Brief Schema

When invoking the coordinator, the more context you provide, the better the output:

```
Required:
- Campaign name
- Primary goal (revenue, list growth, retention, awareness)
- Target audience / Klaviyo segment
- Launch date

Recommended:
- Offer or hook (% off, new product, event, content)
- Channel mix (email only, email + SMS, email + paid)
- Campaign duration
- Email send cadence (1-time, 3-email series, etc.)
- Budget (for paid components)
- Key stakeholders / owners

Optional:
- Notion database to add it to
- Slack channel to post in
- Calendar to add milestones to
- Whether you want a stakeholder email drafted
```

---

## Common Campaign Types

### Promotional Campaign
- Goal: Revenue
- Segments: VIPs first, then engaged subscribers
- Typical send cadence: Launch → Reminder (day 3) → Last chance (day before end)
- Key metric: Revenue per recipient, ROAS

### Product Launch
- Goal: Awareness + first sales
- Segments: Early access (VIPs/waitlist) → General list
- Typical send cadence: Announcement → Product deep-dive → Social proof/reviews
- Key metric: Conversion rate, units sold

### Retention / Win-Back
- Goal: Re-engagement
- Segments: 90-day lapsed, at-risk based on predictive churn
- Typical send cadence: "We miss you" → Incentive → Final attempt
- Key metric: Re-engagement rate, revenue recovered

### Seasonal Push (Holiday, etc.)
- Goal: Revenue + list hygiene
- Segments: Tiered by engagement recency
- Typical send cadence: Early access (VIPs) → Main launch → FOMO → Extension
- Key metric: Revenue, unsubscribe rate vs. baseline

### Lead Gen / List Growth
- Goal: New subscribers
- Segments: Non-subscribers targeted via paid
- Typical elements: Lead magnet, landing page, welcome flow trigger
- Key metric: CPL, welcome flow conversion

---

## Troubleshooting MCP Connections

### Klaviyo MCP not responding
- Check: Is the Klaviyo MCP server running? (`/mcp` in Claude Code to check status)
- Verify: API key has read permissions for lists, segments, campaigns
- Common issue: Private API key expired or rotated

### Notion MCP not finding your database
- Specify the Notion page/database name explicitly: "add to our Marketing Campaigns database in Notion"
- Or provide the Notion URL directly in your prompt
- Check integration has access to the right workspace

### Calendar events going to wrong calendar
- Specify: "add to my [calendar name] calendar"
- Use `gcal_list_calendars` to confirm available calendars first

### Slack posting to wrong channel
- Specify channel name explicitly: "post to #marketing-campaigns"
- If channel is private, the MCP integration needs to be added to that channel
