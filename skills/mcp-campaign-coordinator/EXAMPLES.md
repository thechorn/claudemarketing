# MCP Campaign Coordinator — Examples

## Example 1: Full Campaign Launch

**Prompt:**
```
campaign coordinator: Summer Sale 2026 — 20% off sitewide, launching June 15,
targeting our 30-day active subscribers, 3-email series + SMS blast on launch day.
Post to #marketing-campaigns and add milestones to my work calendar.
```

**What Claude does:**
1. Reads Klaviyo → finds "30-day active" segment (31,204 contacts)
2. Checks Calendar → confirms June 15 has no conflicts
3. Searches Notion → finds "2026 Campaigns" database
4. Creates Notion campaign page with brief populated
5. Creates 5 calendar milestone events
6. Posts brief to #marketing-campaigns in Slack

**Output:**
```
## Campaign: Summer Sale 2026
**Goal:** Revenue — 20% off sitewide
**Launch:** June 15, 2026
**Audience:** 30-Day Active subscribers — 31,204 contacts (verified via Klaviyo)
**Channels:** Email (3-part series) + SMS (launch day blast)

## What Was Created

- [x] Notion: Campaign page created in "2026 Campaigns" → notion.so/summer-sale-2026
- [x] Calendar: 5 milestone events added to Work calendar
- [x] Slack: Brief posted to #marketing-campaigns
- [ ] Klaviyo: Segment confirmed — email series + SMS flow need manual setup in Klaviyo

## Campaign Timeline
| Milestone | Date |
|-----------|------|
| Brief Locked | June 1 |
| Creative Review | June 8 |
| Copy Final | June 10 |
| Tech QA | June 13 |
| Launch | June 15 |
| Results Report | June 22 |

## Klaviyo Setup (Next Steps)
Target segment: "30-Day Active" (31,204 contacts)
Email 1: Launch announcement — June 15 (10am local)
Email 2: Reminder — June 18 (10am local)
Email 3: Last chance — June 21 (10am local)
SMS: Launch day blast — June 15 (12pm local)

⚠️ Klaviyo campaigns cannot be created automatically — set up the email series manually
using the above structure. Segment is confirmed and ready.

## Next Steps
1. Build email series in Klaviyo using "30-Day Active" segment
2. Write campaign emails → use /email-composer for the 3-part series
3. Review and upload creative to the Notion page
4. Confirm owner assignments in the #marketing-campaigns Slack thread
```

---

## Example 2: Plan Only Mode (Pre-Approval)

**Prompt:**
```
campaign coordinator (plan only): Q3 loyalty relaunch — we're refreshing our VIP
program, announcing new tiers, targeting our top 10% of customers. Don't create
anything yet, just show me what needs to happen.
```

**Output:**
```
## Campaign Plan: Q3 Loyalty Relaunch
*Plan only — nothing has been created. Confirm to execute.*

## Recommended Coordination Checklist

**Klaviyo (to be set up manually or confirmed)**
- [ ] Identify/create segment: top 10% by LTV — check Klaviyo predictive analytics
- [ ] Review existing VIP flow — update or archive before launch
- [ ] Tag: create "loyalty-relaunch-2026" campaign tag for tracking
- [ ] Recommend: 3-email announcement series + exclusive early access window

**Notion**
- [ ] Create campaign page in 2026 Campaigns database
- [ ] Populate: program details, new tier structure, email copy brief
- [ ] Add: creative assets checklist (tier badges, email headers)

**Google Calendar**
- [ ] Program launch date (confirm with team)
- [ ] VIP early access window (recommend 72hr before general announce)
- [ ] New tier effective date
- [ ] Review/results date

**Slack**
- [ ] #marketing-campaigns: full team brief
- [ ] DM customer success team: they'll need new tier FAQ
- [ ] #design-requests: badge assets for new tiers

**Gmail**
- [ ] Draft: stakeholder announcement to leadership
- [ ] Draft: partner/affiliate notification if applicable

## Suggested Timeline (working backward from assumed Sept 1 launch)
| Date | Milestone |
|------|-----------|
| Aug 1 | Brief approved, tier structure finalized |
| Aug 8 | Creative brief to design |
| Aug 15 | First email draft complete |
| Aug 22 | All assets reviewed, Klaviyo setup complete |
| Aug 28 | Tech QA — test all flows and links |
| Aug 29 | VIP early access window opens |
| Sep 1 | General launch |
| Sep 8 | Results report |

## Confirm to Execute
Reply "execute" to create the Notion page, add Calendar milestones,
and post to #marketing-campaigns. Or specify which parts to create.
```

---

## Example 3: Quick Launch (Time-Sensitive)

**Prompt:**
```
campaign coordinator (quick launch): Flash sale this Friday — 24hr, 15% off all
orders $75+, email our 60-day actives, SMS our VIPs at noon. Just set up what's needed.
```

**Output:**
```
## Quick Launch: Flash Sale — Friday [date]

**Klaviyo** (manual setup needed — segments confirmed):
- Email: "60-Day Active" segment — 18,442 contacts
- SMS: "VIP" list — 4,211 contacts
- Send time: Email 9am / SMS 12pm Friday

**Slack** ✓ Posted to #marketing-campaigns:
> ⚡ Flash sale launching Friday [date]
> 15% off orders $75+ | 24-hour only
> Email: 60-Day Actives (18,442) @ 9am | SMS: VIPs (4,211) @ noon
> Klaviyo setup needed by EOD Thursday

**Calendar** ✓ Added:
- Thursday: "Flash Sale QA Deadline" — 5pm
- Friday: "Flash Sale Live" — all day
- Saturday: "Flash Sale Ends" — noon

## You need to:
1. Build email + SMS in Klaviyo today (segments ready)
2. Write copy → use /email-composer for a quick flash sale email
3. QA all links and tracking by Thursday 5pm
```

---

## Example 4: Review Mode (Audit Existing Campaign Setup)

**Prompt:**
```
campaign coordinator (review): check the Black Friday campaign setup — I want to
make sure it's properly set up across all our tools before we launch next week
```

**What Claude does:**
1. Searches Notion for "Black Friday" campaign page
2. Checks Klaviyo for Black Friday-tagged campaigns/flows
3. Looks at Calendar for Black Friday milestone events
4. Checks #marketing-campaigns Slack for Black Friday brief

**Output:**
```
## Campaign Review: Black Friday 2026
*Audit of setup across connected tools*

### ✅ Klaviyo
- Campaign "BF2026-VIP-Early" — draft, sending Nov 25 9am to VIP segment (12,847)
- Campaign "BF2026-General" — draft, sending Nov 26 9am to 30-day actives (38,200)
- Campaign "BF2026-LastChance" — draft, sending Nov 29 10am
- Abandonment flow: active, BF discount code added ✓
- Segment health: all three target segments show <2% invalid addresses ✓

### ✅ Notion
- Campaign page exists: "Black Friday 2026" in 2026 Campaigns
- Brief: complete ✓ | Creative checklist: 2 items incomplete ⚠️
  - Missing: mobile banner (1200x628)
  - Missing: SMS header image

### ⚠️ Google Calendar
- Launch day event: exists ✓
- QA deadline: NOT FOUND — recommend adding "BF QA" for Nov 23

### ✅ Slack
- Brief posted to #marketing-campaigns on Nov 8 ✓
- No unresolved questions in thread

## Issues to Resolve Before Launch
1. ⚠️ Upload 2 missing creative assets to Notion (mobile banner + SMS header)
2. ⚠️ Add "BF QA Deadline" to Calendar — Nov 23 EOD
3. Consider: schedule a #marketing-campaigns reminder for Nov 24 (day before VIP launch)

Overall readiness: 87% — address the 2 asset gaps and you're ready to launch.
```

---

## Example 5: Full Chain with Multiple Skills

**Full workflow for a product launch:**

```
Step 1 — Research
"deep research: what are the best-performing DTC product launch email sequences in 2026?"

Step 2 — Brief
"Now let's plan the launch. campaign coordinator (plan only): new product launch —
[Product Name], launching April 1, targeting our full active list, 4-email sequence
over 2 weeks, SMS for VIPs"

Step 3 — Write
"Great. Now use email-composer to write all 4 emails for the launch sequence:
teaser, launch, social proof, last-chance. Brand voice is [X], product is [Y]"

Step 4 — Execute
"campaign coordinator: execute the plan — create everything in Notion, Calendar,
and Slack. I'll set up Klaviyo manually."

Step 5 — Track
"After launch, use klaviyo-analyst to pull the campaign performance and
pro-deck-builder to create the results deck"
```

This chain takes a product launch from research → brief → copy → coordination → reporting, with each skill handling its domain of expertise.
