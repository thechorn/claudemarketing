# Klaviyo Executive Report — Oregon Soap Company
**Period: Feb 22 – Mar 24, 2026 (Last 30 Days)**
*Report generated: March 24, 2026*

---

## Executive Summary

Oregon Soap Company sent **4 email campaigns** and ran **5 live flows** over the past 30 days, generating an estimated **$8,163 in attributed email/SMS revenue**. Open rates on campaigns are healthy and above benchmark. However, three critical issues demand immediate attention: a **severe B2B list deliverability failure** (11.2% bounce rate), an **abandoned cart flow that is nearly invisible** (8.1% open rate vs. 40%+ benchmark), and a **large gap in lifecycle automation** — no winback, browse abandonment, sunset, replenishment, or subscription lifecycle flows.

---

## 1. Campaign Performance

### Sent Campaigns — Last 30 Days

| Campaign | Sent | Recipients | Open Rate | Click Rate | CTOR | Conv. | Revenue | Bounce | Unsub |
|---|---|---|---|---|---|---|---|---|---|
| Buy More Save More | Feb 27 | 11,913 | 34.3% | 1.4% | 4.2% | 24 | $1,640 | 0.71% | 0.67% |
| EcoFriendly Message | Mar 20 | 12,640 | 31.6% | 1.5% | 4.6% | 29 | $2,232 | 0.74% | 0.50% |
| **B2B: Fall Special** | **Mar 20** | **1,984** | **41.6%** | **1.1%** | **2.7%** | **0** | **$0** | **11.2% 🚨** | **1.70% 🚨** |
| EcoFriendly Message | Mar 23 | 12,630 | 29.2% | 1.0% | 3.4% | 25 | $1,568 | 0.47% | 0.38% |

**Total Campaign Revenue: $5,440**

### Campaign Benchmarks vs. Actual (DTC)

| Metric | Benchmark Good | Benchmark Great | Actual (DTC Campaigns) | Status |
|---|---|---|---|---|
| Open Rate | 20–25% | 30%+ | 31–34% | ✅ Great |
| Click Rate | 2–3% | 4%+ | 1.0–1.5% | ⚠️ Below |
| CTOR | 10–15% | 18%+ | 3.4–4.6% | 🔴 Warning |
| Bounce Rate | <1% | <0.5% | 0.47–0.74% | ✅ Good |
| Unsub Rate | <0.3% | <0.1% | 0.38–0.67% | ⚠️ Elevated |
| Spam Complaint | <0.05% | <0.02% | 0.008–0.017% | ✅ Good |

### Key Campaign Observations

**Strong:** Open rates are well above the 25% DTC good benchmark — the audience is engaged and subject lines are working. The "EcoFriendly Message" sent Mar 20 was the top performer: $2,232 revenue, 31.6% open, 1.5% click.

**Weakness — Click Rate:** At 1.0–1.5%, click rates are below the 2–3% good threshold. CTORs of 3–5% (vs. 10–15% benchmark) indicate that people are opening but not clicking through. The email body content, CTA placement, or offer strength needs improvement.

**Weakness — Unsubscribe Rate:** Three of four campaigns are above the 0.3% warning threshold. The Feb 27 "Buy More Save More" hit 0.67% — more than 2x the warning level. Promotional fatigue or audience mismatch may be contributing. All four campaigns are targeting the same "All Contacts" + Newsletter + Pop-up Opt-in audiences with no exclusions.

---

## 2. B2B Campaign — Critical Deliverability Alert 🚨

The **"B2B: Fall Special - Final Days"** send (Mar 20, Business Customers list) is a serious issue:

| Metric | Actual | Warning Threshold |
|---|---|---|
| Bounce Rate | **11.24%** | >1% |
| Unsubscribe Rate | **1.70%** | >0.5% |
| Conversions | **0** | — |
| Revenue | **$0** | — |

**An 11.24% bounce rate is 10x the warning threshold.** This means the Business Customers list contains a high proportion of invalid, stale, or unreachable addresses. Klaviyo will begin suppressing future sends to these addresses automatically, but the damage to sending reputation is already in progress.

**Immediate actions required:**
1. **Pause all sends to the Business Customers list** until list health is resolved
2. Audit the list source — how were these contacts acquired? When were they last validated?
3. Export and run through an email verification service (ZeroBounce, NeverBounce, or similar)
4. Rebuild the B2B list using only contacts who have engaged in the last 12 months
5. Separate B2B sends to a subdomain or dedicated IP to protect consumer deliverability

There is also a **duplicate draft** of this same campaign ("B2B: Fall Special - Final Days", status: Draft) sitting in the account — do not send it.

---

## 3. Flow Performance

### Flow Aggregates — Last 30 Days

| Flow | Channel | Recipients | Open Rate | Click Rate | Conv. Rate | Revenue | RPR |
|---|---|---|---|---|---|---|---|
| Welcome Series | Email | 1,431 | 38.3% | 2.6% | 2.18% | $1,758 | $1.24 |
| Post Purchase | Email | 1,869 | 46.6% | 3.2% | 0.32% | $252 | $0.13 |
| Abandoned Cart | Email | 3,092 | 8.1% 🚨 | 0.47% | 0.13% | $293 | $0.10 |
| SMS Welcome Series | SMS | 75 | — | 21.3% | 8.0% | $335 | $4.47 |
| Happy Birthday | Email | 34 | 76.5% | 0% | 5.9% | $86 | $2.52 |

**Total Flow Revenue: $2,723**

### Revenue Attribution

| Source | Revenue | % of Total |
|---|---|---|
| Campaigns | $5,440 | 66.6% |
| Flows | $2,723 | 33.4% |
| **Total** | **$8,163** | 100% |

**Flow revenue at 33.4% is in the "Good" range** (30–40% benchmark) but has significant headroom — adding a winback and browse abandonment flow alone could push this toward 45–50%.

### Flow Deep Dives

**Welcome Series — Best Performer**
The discount email (message WAhGKd) is the star: 48.1% open, 7.2% click, **7.2% conversion rate**, $1,615 in revenue from just 397 sends. This one message accounts for 91.8% of the entire Welcome Series revenue. The other 4–5 messages in the series are generating minimal conversion (0–0.4% each). Review and strengthen messages 2–5 with better offers or content progressions.

**Post Purchase — High Opens, Low Conversion**
Open rates are excellent (43–54% across messages), but conversion rate is only 0.32% — 10x lower than the discount email in welcome. Post purchase is not effectively driving repeat purchase. Likely missing a strong cross-sell or product recommendation block. Message XdZPTD stands out with an 8.1% click rate (vs. 0.4–3.2% for others) — examine what makes it different.

**Abandoned Cart — Critical Underperformance 🚨**
An 8.1% aggregate open rate for abandoned cart is a major red flag. DTC abandoned cart flows typically achieve 40–50% open rates because they are highly relevant. At 3,092 recipients, this is the highest-volume flow, yet it's generating the least revenue per recipient ($0.10). Possible causes:
- Smart Send may be blocking delivery to recently emailed contacts (3 campaigns in 30 days = high frequency)
- The 87.8% delivery rate on one message (WTrz6N) suggests a data quality issue on certain trigger conditions
- Subject lines may not be personalizing on product name
- Timing of first message (check if it's delayed >1 hour from cart abandonment)

**SMS Welcome Series — Punching Above Its Weight**
Only 75 recipients but $4.47 revenue per recipient — the highest RPR in the account. The second SMS message (WyxXhH) achieved a **14.6% conversion rate**. SMS is clearly effective; the subscriber list is small (75 active in 30 days) and growing the SMS subscriber base should be a priority.

---

## 4. Flow Inventory & Gaps

### Current Live Flows

| Flow | Trigger | Status | Gap Assessment |
|---|---|---|---|
| Welcome Series | Added to List | ✅ Live | Needs message strengthening |
| Abandoned Cart | Metric (Checkout Started) | ✅ Live | ⚠️ Underperforming — needs urgent audit |
| Post Purchase | Metric (Placed Order) | ✅ Live | ⚠️ Low conversion, needs cross-sell |
| SMS Welcome Series | Metric | ✅ Live | ✅ Performing well |
| Happy Birthday | Date Based | ✅ Live | ✅ Small but effective |

### Missing Essential Flows — Revenue Leakage

| Missing Flow | Priority | Est. Revenue Opportunity |
|---|---|---|
| **Browse Abandonment** | 🔴 High | 1–3% of site visitors who view products = large volume |
| **Winback / Re-engagement** | 🔴 High | Reactivating lapsed buyers (likely 30–40% of list) |
| **Sunset / Suppression** | 🔴 High | Required to protect deliverability given elevated unsubs |
| **Replenishment** | 🟡 Medium | Soap is a consumable — predictable repurchase cycle (30–60 days) |
| **Review Request** | 🟡 Medium | No review platform integration visible |
| **PayWhirl Subscription Lifecycle** | 🟡 Medium | 8 PayWhirl events tracked, zero flows responding to them |
| **Back in Stock** | 🟡 Medium | "Subscribed to Back in Stock" metric exists but no flow |

**3 unconfigured "Essential Flow Recommendation_" drafts** were created in July 2025 and never built out. These should be either configured or deleted to reduce clutter.

**Draft Post-Purchase Followup (Order Count Split)** was created Feb 27, 2026 — never activated. This is a high-value flow to prioritize.

---

## 5. Event Schema & Integration Health

### Integration Inventory

| Source | Events | Health |
|---|---|---|
| Shopify | Placed Order, Checkout Started, Viewed Product, Fulfilled Order, Cancelled Order, Refunded Order, Added to Cart, Viewed Collection, Submitted Search, + fulfillment events | ✅ Healthy |
| PayWhirl Subscriptions | 8 subscription lifecycle events | ⚠️ Tracked but unused in flows |
| API (custom) | Active on Site, Viewed Product, Form events | ⚠️ Duplicate issue (see below) |
| Klaviyo Internal | All standard email/SMS engagement metrics | ✅ Standard |

### Event Schema Issues

**Duplicate "Active on Site" metrics** — two separate metrics with this name:
- `RcWHDN` — created March 2024
- `W6hYGr` — created March 16, 2026 (8 days ago)

This suggests a new tracking implementation was deployed that created a second event stream. This will cause inconsistent data in flows and segments that rely on site activity. The newer metric needs investigation — determine which source is firing it and whether the March 2024 metric is still receiving events.

**PayWhirl events are being tracked but not used** — 8 subscription events (Created, Cancelled, Paused, Payment Failed, etc.) exist in the account since August 2025 with no flows triggering off them. This is 7 months of missed automation opportunity.

---

## 6. Segmentation Health

### Segment Inventory (8 total)

| Segment | Type | Stars | Notes |
|---|---|---|---|
| All Contacts | Master | ⭐ | Used in all campaign sends |
| Repeat Purchasers | Behavioral | — | Good foundation |
| Bar Soap Purchasers Since Jan 1 2025 | Product-Based | — | Good for cross-sell |
| Foaming Soap Purchases After Jan 1, 2025 | Product-Based | — | Good for cross-sell |
| Predicted Next Order Date - 7 days | Predictive | — | High value — is it being used? |
| Google Ads Customers | Acquisition | — | Ad platform sync |
| Google Ads \| All Buyers \| Shopify | Acquisition | — | Ad platform sync |
| Google Ads \| Shopify \| Castile Soap Purchasers | Acquisition | — | Ad platform sync |

**Segmentation gaps:**
- No engagement tiers (Active 0–30d, Warm 31–90d, At-Risk 91–180d, Lapsed 180d+) — this is why campaigns are showing elevated unsubscribe rates (sending to everyone including disengaged contacts)
- No first-time buyer vs. repeat buyer split used in campaign sends
- "Predicted Next Order Date - 7 days" segment exists but there's no campaign calendar around it — this is a high-conversion targeting opportunity
- No SMS subscriber segment visible
- All DTC campaigns are sent to "All Contacts" with no suppression of recent purchasers or disengaged contacts

---

## 7. List Health

| List | Opt-in Type | Notes |
|---|---|---|
| Newsletter | Double | Primary consumer list |
| Pop-up Opt-in | Single | ⚠️ Single opt-in — higher risk of invalid addresses |
| SMS Subscribers | Double | ✅ |
| Business Customers | Double | 🚨 Severe bounce issue — see Section 2 |
| Preview List | Double | Internal testing |
| Tariff Send | Double | One-off/situational |

**Pop-up Opt-in using single opt-in** is worth monitoring — while it maximizes list growth speed, it accepts lower-quality addresses. Given that DTC campaigns are already hitting 0.5–0.67% unsub rates, the Pop-up Opt-in list quality may be a contributing factor.

---

## 8. Top Recommendations (Prioritized)

### Tier 1 — Fix Now (Deliverability & Revenue Risk)

**1. Quarantine the Business Customers list immediately**
- Bounce rate of 11.24% is a deliverability emergency
- Verify all addresses before next send
- Expected impact: Protect sender reputation, prevent Gmail/Outlook throttling

**2. Audit and fix Abandoned Cart flow**
- 8.1% open rate vs. 40%+ benchmark means ~32% of potential openers are being missed
- Check Smart Send settings (likely blocking sends to recently emailed contacts)
- Check trigger timing — first email should fire within 1 hour of cart abandonment
- Test personalized subject line: "You left [Product Name] behind"
- Expected impact: 3–5x increase in open rates = $600–$1,000+ additional monthly revenue from current volume

**3. Build engagement tiers and suppress disengaged contacts from campaigns**
- Create segments: Active (opened/clicked in 30 days), Warm (31–90 days), Lapsed (90+ days)
- Exclude Lapsed from all promotional sends
- Expected impact: Reduce unsubscribe rates below 0.3%, improve deliverability scoring

### Tier 2 — Build Next (Automation Gaps)

**4. Activate the Post-Purchase Order Count Split flow (already drafted)**
- Split first-time buyers (cross-sell) vs. repeat buyers (loyalty/reward)
- Replace generic post-purchase flow with this more targeted version
- Expected impact: Improve 0.32% conversion rate toward 1–2%

**5. Launch Browse Abandonment flow**
- "Viewed Product" metric is firing from Shopify integration
- Build 2-email sequence: trigger on Viewed Product, exclude recent purchasers and active cart abandonments
- Expected impact: Largest untapped flow opportunity in this account

**6. Launch Winback flow (60/90/120 day)**
- Target customers who haven't purchased in 60–120 days
- Soap is consumable — a 3-email winback with a discount on replenishment items should perform well
- Expected impact: 5–15% reactivation rate on lapsed segment

**7. Build PayWhirl subscription lifecycle flows**
- Subscription Created → onboarding welcome
- Payment Failed → recovery sequence
- Subscription Cancelled → winback
- Expected impact: Reduce churn, recover failed payment revenue

### Tier 3 — Optimize (Performance Improvements)

**8. Strengthen Welcome Series messages 2–5**
- Message WAhGKd (likely the discount email) drives 91.8% of welcome series revenue
- Other messages need stronger CTAs, product education, or social proof blocks
- A/B test subject lines on messages 2–3

**9. Grow SMS subscriber list**
- SMS Welcome Series has the highest RPR in the account ($4.47 vs. $1.24 for email welcome)
- Add SMS opt-in to post-purchase flow and checkout experience
- Consider a dedicated SMS opt-in incentive campaign

**10. Resolve duplicate "Active on Site" metric**
- Investigate `W6hYGr` (created Mar 16, 2026) vs. `RcWHDN` (Mar 2024)
- Consolidate to single event source to maintain clean segmentation data

**11. Clean up draft campaigns**
- 9 drafts currently sitting in account including duplicates (2x EcoFriendly, 2x Elevate Your Soap Game, 2x Foaming Handwash)
- Archive or delete unused drafts to maintain a clean workspace

---

## Scorecard Summary

| Category | Score | Notes |
|---|---|---|
| Campaign Open Rates | ✅ Great | 29–34% — above benchmark |
| Campaign Click Rates | ⚠️ Below | 1.0–1.5% — needs body content improvement |
| Abandoned Cart Flow | 🔴 Critical | 8.1% open rate — urgent audit needed |
| B2B Deliverability | 🔴 Critical | 11.2% bounce rate — emergency |
| Flow Coverage | 🔴 Poor | 5 of 10 essential flows missing |
| Revenue Attribution | ✅ Good | 33.4% from flows (benchmark: 30–40%) |
| SMS Performance | ✅ Strong | $4.47 RPR — highest in account |
| Segmentation | ⚠️ Basic | No engagement tiers, all sends to All Contacts |
| Event Schema | ⚠️ Issues | Duplicate Active on Site, PayWhirl unused |
| List Health (Consumer) | ✅ Good | <1% bounce on all DTC sends |
| List Health (B2B) | 🔴 Critical | Needs immediate remediation |

---

*Data sourced via Klaviyo API. Attribution based on Klaviyo's default 5-day email / 24-hour SMS click-based attribution windows.*
