---
name: deep-research
description: "Run deep, multi-source web research on any marketing topic in an isolated Explore subagent — competitive intelligence, market sizing, audience profiling, trend analysis, brand benchmarking, and industry data. Forks context so heavy research doesn't pollute your main conversation. Returns a structured research brief with findings, data points, and cited sources. Use mid-workflow when you need real intelligence before writing copy, building strategy, or presenting to a client."
context: fork
agent: Explore
license: MIT
origin: custom
author: Rebecca Rae Barton
author_url: https://github.com/thatrebeccarae
metadata:
  version: 1.0.0
  category: strategy
  domain: research
  updated: 2026-03-25
  tested: 2026-03-25
  tested_with: "Claude Code v2.1"
---

# Deep Research

Context-isolated marketing research agent. Forks into an Explore subagent to gather multi-source intelligence on any topic and returns a structured brief — without filling your main conversation with search noise.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/deep-research ~/.claude/skills/
```

## How It Works

When this skill activates, Claude forks a new Explore subagent with read-only tools (WebSearch, WebFetch, Glob, Grep, Read). The subagent researches your topic thoroughly across multiple sources and returns a structured brief. Your main conversation context stays clean throughout.

This implements the **`context: fork` + `agent: Explore`** pattern from Anthropic's Agent Skills course — the recommended approach for any research task that would otherwise balloon your context window.

## Research Modes

Adapt depth to your needs by specifying the mode:

- **Quick scan** — 3–5 sources, key facts only, ~2 min
- **Standard brief** — 8–12 sources, structured findings, ~5 min
- **Deep dive** — 15+ sources, full analysis with data, ~10 min (default)

## Output Structure

Every research brief returns:

```
## Executive Summary
2–3 sentence synthesis of the most important findings.

## Key Findings
Numbered, specific, data-backed insights.

## Competitive Landscape (if applicable)
What competitors are doing. Gaps and opportunities.

## Audience Intelligence (if applicable)
Who buys, why they buy, exact language they use.

## Data Points & Statistics
Specific numbers, market size, growth rates, benchmarks.

## Sources
All URLs cited with brief notes on source quality.

## Gaps & Caveats
What couldn't be verified. Where to dig further.
```

## Research Categories

### Competitive Intelligence
- Competitor positioning, messaging, pricing
- Ad creative angles and channels in use
- Product differentiators and gaps
- Recent launches, funding, pivots

### Market Intelligence
- TAM/SAM/SOM estimates
- Growth rates and projections
- Key players and market share
- Regulatory or macro tailwinds/headwinds

### Audience Intelligence
- Where the ICP spends time online
- Exact pain point language from forums, reviews, communities
- Buying triggers and objections
- Influencers and trusted voices

### Trend Research
- Emerging platform behaviors
- Content format trends
- Search volume trends
- Industry shifts and signals

### Brand Intelligence
- How competitors are perceived
- Review sentiment analysis
- Brand voice and positioning patterns
- PR and content strategy signals

## Usage Examples

```
deep research: who are the top 5 email marketing platforms competing with Klaviyo and how do they position themselves?

deep research (quick scan): what are the current open rate benchmarks for e-commerce email in 2026?

deep research (deep dive): build a competitive landscape for DTC skincare brands targeting Gen Z women — positioning, pricing, channels, and key differentiators

deep research: what are the biggest pain points DTC founders have with their email marketing agency? find exact language from Reddit, Twitter/X, and Trustpilot
```

## Combining with Other Skills

Deep Research is designed to feed into other skills:

```
1. deep research → icp-research       (validate personas with real data)
2. deep research → market-research     (ground reports in current intelligence)
3. deep research → competitor-ads-analyst  (layer in live ad data)
4. deep research → brand-voice-guidelines  (benchmark against competitor voices)
5. deep research → pricing-strategy    (anchor pricing decisions in market data)
```

## Notes

- Requires web search access (Claude Code with web tools enabled)
- For codebase research, the built-in Explore agent is faster — this skill is optimized for web/marketing intelligence
- Source quality varies; flag critical decisions for human verification
- For ongoing competitive monitoring, pair with `research-digest` for recurring briefs
