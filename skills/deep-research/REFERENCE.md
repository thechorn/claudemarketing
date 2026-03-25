# Deep Research — Reference

## The context: fork Pattern

This skill uses two frontmatter fields introduced in the Agent Skills open standard:

```yaml
context: fork
agent: Explore
```

### What `context: fork` does
- Creates an isolated copy of the conversation context for the subagent
- The subagent's tool calls and outputs do NOT appear in your main conversation
- Results are summarized and returned as a single message
- Prevents research noise (dozens of web fetches, search results) from consuming your context window
- Particularly valuable for research tasks that involve 10–20+ tool calls

### What `agent: Explore` does
- Routes the forked task to Claude's built-in Explore subagent
- Explore is optimized for read-only information gathering
- Has access to: WebSearch, WebFetch, Glob, Grep, Read
- Does NOT have write tools (no Edit, Write, Bash) — safe for research
- Returns structured summaries rather than raw tool output

### When to use fork vs not
| Situation | Use fork? |
|-----------|-----------|
| Research with 10+ web fetches | Yes |
| Quick 1–2 source lookups | No (just ask directly) |
| Competitive landscape analysis | Yes |
| Checking a single stat | No |
| ICP deep dive across communities | Yes |
| Reading one article | No |

---

## Source Quality Tiers

When evaluating research sources, apply this hierarchy:

### Tier 1 — Primary Data (highest confidence)
- Official company investor relations / press releases
- Government and regulatory filings
- Peer-reviewed research and academic studies
- Platform-published benchmark reports (Meta, Google, Klaviyo)

### Tier 2 — Industry Research (high confidence)
- Gartner, Forrester, IDC, Nielsen, eMarketer reports
- Industry association publications
- Major trade publications (Marketing Week, Adweek, Digiday)

### Tier 3 — Practitioner Sources (moderate confidence)
- Agency benchmark reports (Mailchimp, HubSpot, Campaign Monitor)
- SaaS platform state-of-industry reports
- LinkedIn thought leadership with cited data

### Tier 4 — Community Intelligence (qualitative value)
- Reddit (r/entrepreneur, r/ecommerce, r/marketing, r/klaviyo)
- Twitter/X threads from practitioners
- Product review sites (G2, Trustpilot, Capterra)
- Industry forums and Discord communities

---

## Research Frameworks by Use Case

### Competitive Positioning Analysis
For each competitor, gather:
1. **Positioning statement** — how they describe themselves (homepage, hero copy)
2. **Target segment** — who they're visibly going after
3. **Key differentiators** — what they claim is unique
4. **Pricing signals** — model (freemium/per seat/% revenue), ranges visible
5. **Channel presence** — which platforms they're active on
6. **Content strategy** — blog topics, ad angles, social themes
7. **Recent moves** — funding, product launches, partnerships, pivots

### Market Sizing Research
Gather multiple estimates and triangulate:
1. Top-down: industry reports (TAM)
2. Bottom-up: count of buyers × avg contract value (SAM)
3. Competitive: sum of disclosed revenues of key players
4. Cross-reference at least 3 independent sources
5. Note year of data — market size data ages fast

### Audience Intelligence via Community Mining
Community sources for B2C/DTC:
- Reddit: r/femalefashionadvice, r/skincareaddiction, r/personalfinance, r/fitness, etc.
- Twitter/X searches: product name + "hate", "love", "switched", "wish"
- Amazon reviews: 3-star reviews reveal the most nuanced feedback
- App store reviews for mobile-first brands
- Facebook Groups (can't scrape, but public posts are indexable)

Community sources for B2B/SaaS:
- Reddit: r/entrepreneur, r/startups, r/marketing, r/SaaS
- G2, Capterra, Trustpilot reviews
- LinkedIn comments on competitor posts
- Hacker News "Ask HN" threads

---

## Prompt Engineering for Better Research

### Be specific about the research question
```
❌ "research my competitors"
✓ "research the top 5 email marketing platforms for e-commerce brands under $10M ARR — focus on positioning, pricing, and key differentiators vs Klaviyo"
```

### Specify the output you need
```
❌ "deep research: trends in email marketing"
✓ "deep research: what are the 3 biggest shifts in email marketing strategy for DTC brands in 2025–2026? I need specific examples and data points to include in a client deck"
```

### Name the sources you want prioritized
```
"deep research (focus on Reddit and Trustpilot reviews): what are the most common complaints DTC founders have about email marketing agencies?"
```

### Scope the depth
```
"deep research (quick scan): just need current open rate benchmarks for fashion e-commerce — 3 sources is fine"
```

---

## Combining with MCP Tools

When this skill is used alongside active MCP connections, Claude can layer in live data:

| MCP Tool | What it adds to research |
|----------|-------------------------|
| Klaviyo MCP | Your actual list metrics to benchmark against industry data |
| Google Analytics | Your traffic sources to compare against channel research findings |
| Gmail MCP | Customer replies and feedback to add qualitative color |
| Notion MCP | Save research output directly to a project database |
| Slack MCP | Share research brief to team channel immediately |

Example: "deep research on Klaviyo alternatives, then compare their pricing against our current Klaviyo costs from [account details]"

---

## Agent Skills Open Standard

This skill implements the `context: fork` pattern from the Agent Skills specification:
- Standard published: December 2025 by Anthropic
- Adopted by: Claude Code, OpenAI Codex CLI, ChatGPT
- Spec reference: https://agentskills.io
- Official Anthropic skills repo: https://github.com/anthropics/skills
