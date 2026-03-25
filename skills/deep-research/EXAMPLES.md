# Deep Research — Examples

## Example 1: Competitive Landscape (Standard Brief)

**Prompt:**
```
deep research: who are Klaviyo's main competitors for DTC e-commerce brands — positioning, pricing, and what they're winning on
```

**Output:**
```
## Executive Summary
Klaviyo's primary competitors for DTC e-commerce are Omnisend, Postscript, Attentive,
Drip, and ActiveCampaign. Omnisend is winning on price among sub-$1M brands; Attentive
and Postscript dominate SMS-first plays; Drip appeals to "anti-big-tech" founders.
Klaviyo's moat is its depth of Shopify data integration and predictive analytics, but
it's increasingly perceived as expensive for early-stage brands.

## Key Findings
1. Omnisend's core message: "Klaviyo features at half the price" — actively targeting
   Klaviyo churners with migration support
2. Attentive positions as SMS-first with email as secondary; 6,500+ enterprise customers;
   avg contract $36K/year
3. Postscript is SMS-only, very strong with Shopify merchants under $5M GMV
4. Drip messaging: "not a corporate email platform" — appeals to indie brand founders
   allergic to enterprise software
5. ActiveCampaign plays in B2B/service hybrid — less DTC-specific, but undercutting on
   price at scale

## Competitive Landscape

| Platform | Core Position | Pricing Signal | Winning Segment |
|----------|---------------|----------------|-----------------|
| Omnisend | Budget Klaviyo alternative | ~40–50% less at same contacts | Sub-$3M DTC |
| Attentive | Enterprise SMS+email | $1K–$5K/mo+ | Mid-market, retail |
| Postscript | SMS specialist | Per-message pricing | Shopify-native brands |
| Drip | Indie brand email | ~$39/mo for 2,500 contacts | Anti-enterprise segment |
| ActiveCampaign | Automation depth | $149/mo+ for CRM+email | B2B/hybrid brands |

## Audience Intelligence
Reddit/r/klaviyo and r/ecommerce common complaints about Klaviyo:
- "Pricing scales too fast once you hit 50K+ contacts"
- "Customer support is terrible after you're not a new customer"
- "The analytics are great but I'm paying for features I don't use"

Common reasons brands stay on Klaviyo:
- "Nothing else has the same Shopify data depth"
- "Predictive CLV and churn risk are genuinely useful"
- "Switching cost is too high — flows would take weeks to rebuild"

## Data Points & Statistics
- Klaviyo IPO'd Sept 2023, valued at ~$9.2B; 2024 revenue ~$937M (+34% YoY)
- Omnisend: 125K+ customers as of 2025, mostly SMB e-commerce
- Email + SMS platform market growing at ~12% CAGR through 2028 (Forrester, 2025)
- Average Klaviyo contract for brands $1M–$10M GMV: $400–$1,200/mo

## Sources
- [Omnisend vs Klaviyo comparison page](https://omnisend.com/vs/klaviyo) — vendor-biased but data-rich
- [r/klaviyo — common switching discussion threads](https://reddit.com/r/klaviyo) — qualitative
- [Klaviyo 2024 Annual Report](https://ir.klaviyo.com) — revenue/growth data
- [G2 Email Marketing category](https://g2.com/categories/email-marketing) — review sentiment

## Gaps & Caveats
- Attentive and Postscript pricing is not publicly listed; estimates from G2 reviews
- Market share data for sub-$1M DTC segment is not independently verified
- Klaviyo actively updates pricing — verify current rates at klaviyo.com/pricing
```

---

## Example 2: Audience Intelligence via Community Mining

**Prompt:**
```
deep research (deep dive): what are the real pain points DTC founders have with paid social in 2026? find exact language from Reddit, Twitter/X, and founder communities
```

**Output (excerpt):**
```
## Executive Summary
DTC founders in 2026 are most frustrated with three things: iOS/signal loss still
hasn't been fully solved by CAPI and Meta's workarounds; creative production costs
have exploded as the winning ad format cycles faster; and attribution between Meta and
Google remains a black box that makes budget allocation feel like guessing.

## Key Findings
1. "Creative fatigue is the new iOS problem" — founders report needing 3–5x more
   creative assets than 2 years ago; winners are running 20–40 ad variations monthly
2. Meta's Advantage+ is forcing loss of control — "I can't tell where my money is going
   anymore" is the most common refrain in r/FacebookAds (2025–2026 threads)
3. TikTok Shops changing the paid social calculus — brands reporting organic TikTok
   converting better than paid; paid is used to amplify proven organic content
4. Attribution chaos: "My Meta dashboard says $2 ROAS, my Shopify says $0.80.
   I don't know what's true." (r/ecommerce, 847 upvotes, March 2026)

## Exact Language from Communities (Voice-of-Customer Gold)
From Reddit r/FacebookAds:
- "Advantage+ ate my targeting and I can't get it back"
- "I'm basically paying Meta to figure out my audience for me at this point"
- "The algorithm works until it doesn't and then you start over from zero"

From Twitter/X founder threads:
- "Paid social is a tax on not having an organic audience"
- "I'd rather put that $10K into influencer seeding than Meta ads in 2026"
- "The brands winning on paid right now all have someone who can produce UGC daily"

...
```

---

## Example 3: Quick Scan for a Specific Data Point

**Prompt:**
```
deep research (quick scan): current email open rate benchmarks for e-commerce — just need 3–4 data points for a client presentation
```

**Output:**
```
## Executive Summary
Industry benchmarks for e-commerce email open rates in 2025–2026 cluster around
35–45% for segmented lists, with significant variance by list quality and send volume.

## Key Data Points
1. Klaviyo 2025 Email Benchmark Report: e-commerce average open rate = 38.5%
   (up from 33.2% in 2023 due to iOS MPP inflation)
2. Mailchimp 2025 Benchmarks: retail/e-commerce = 21.3% (non-MPP adjusted)
3. Campaign Monitor 2025: recommended benchmark = 35–40% for "healthy" e-commerce list
4. Litmus 2025 State of Email: brands with >500K subscribers average 28%;
   brands with <25K subscribers average 44%

## Important Caveat
Post-iOS 15 (2021), open rates are inflated by Apple Mail Privacy Protection (MPP),
which pre-fetches emails and registers opens even when not read.
True engaged open rate is better measured by click rate (benchmark: 2.5–3.5% for
e-commerce) or revenue per email sent.

## Sources
- Klaviyo 2025 Email Benchmark Report — https://klaviyo.com/resources/benchmarks
- Mailchimp 2025 Industry Benchmarks — https://mailchimp.com/resources/email-marketing-benchmarks
- Campaign Monitor 2025 — https://campaignmonitor.com/resources/guides/email-marketing-benchmarks
```

---

## Example 4: Mid-Workflow Research (Chained with Another Skill)

**Prompt:**
```
Before we build this market research report on the fitness supplement space, run a
deep research brief on the top 5 DTC supplement brands by estimated revenue —
positioning, channels, and recent moves. Then we'll use that to ground the report.
```

**What happens:**
1. Deep research skill forks into Explore subagent
2. Explore gathers data on AG1, Momentous, Legion Athletics, Transparent Labs, GHOST
3. Returns structured brief to main conversation
4. You continue: "Great — now use market-research skill to build the full report using these findings as the competitive section"

This is the core workflow pattern from Anthropic's Agent Skills course: research in a fork, synthesize in main context, produce deliverable with a specialized skill.

---

## Example 5: Trend Research for Content Strategy

**Prompt:**
```
deep research: what content formats and topics are performing best for B2B SaaS marketing
teams on LinkedIn in Q1 2026? I need this to brief our content team.
```

**Output (excerpt):**
```
## Executive Summary
LinkedIn in early 2026 is heavily rewarding "earned insight" content — posts that
share data from internal experiments, contrarian takes backed by evidence, and
practitioner-to-practitioner knowledge. Carousel posts still outperform on saves;
short video (under 90 seconds) is growing fastest for reach; newsletters are the
highest-trust format for lead gen.

## Key Findings
1. "Hot take + data" format: contrarian headline + 1 internal data point + short
   explanation = highest engagement-to-follower ratio in B2B SaaS
2. Carousel posts: 3.2× more saves than text posts (Socialinsider 2025 LinkedIn Report)
3. Video under 90 seconds: +67% reach vs. same content as static post
4. Newsletter subscribers convert at 3–5× higher rate than regular followers
   (multiple case studies, Lempire 2025)
5. Top performing topics: AI ROI stories, hiring/team building, founder transparency,
   "we tried X and here's what actually happened"
...
```
