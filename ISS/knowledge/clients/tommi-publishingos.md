# Client: Tommi — PublishingOS

> Last updated: 2026-03-25

## Overview
- **Client:** Tommi
- **Business:** PublishingOS
- **Model:** Ebook publishing on major platforms (Amazon, Kindle, etc.)
- **Status:** Active
- **Kaua's Rev-Share:** 12.5% of cash collected + setup fee at engagement start

## Revenue
| Metric | Current | Target (end of Q2 2026) |
|--------|---------|--------------------------|
| Client monthly revenue | ~$100K | $300K |
| Kaua's monthly take | ~$12,500 | $37,500 |

## Offers (Webinar)
| Tier | Structure | Price |
|------|-----------|-------|
| Low/mid-ticket (downsell) | One-time | $1,500 (downsell from $2K down option) |
| Mid-ticket | $2,000 down, pay plan | $4,000 total |
| High-ticket | One-time | $7,000 |
| Done-For-You | One-time | $12,000 |
| Done-For-You Premium | One-time | $15,000 |

**Primary offer: $7,000 (most closes happen here)**
**Blended deal value (working assumption): ~$7,000**

## Funnel Structure

### Primary: Live Webinar Funnel
`Meta Ads → Registration page → Pre-webinar sequence → Live webinar → Offer pitch → Close`

**Current webinar show rate: 20.14%** — bottom of industry
- Registrants per webinar: 1,000–1,500 (avg ~1,250)
- Webinar cadence: **Bi-weekly now → moving to weekly soon**
- Close rate: 44% (on calls booked from webinar CTA)
- No replay advertised ✓ (eliminates one root cause)

### Secondary: VSL Funnel (evergreen — used when no live webinar)
`Meta Ads → VSL page → CTA → [next step — to fill]`

---

## Sequence Audit: Pre-Webinar (Current State)

### Email Sequence (9 emails)
- 6 of 9 emails contain nurturing content: YouTube videos, Skool community, free gifts
- 3 of 9 are presumably reminder-focused
- **Problem:** Nurture content sends people AWAY from the webinar. YouTube, Skool, and free gifts train the lead to consume content passively — not show up live. The pre-webinar sequence has one job: build urgency to attend. It's doing the opposite.

### SMS Sequence (Current)
| Timing | Content |
|--------|---------|
| 3 days out | YouTube video |
| 2 days out | Skool community link |
| 3 hours before | Reminder SMS |
| 1 hour 15 min before | Reminder SMS |
| 1 hour before | Reminder SMS |
| 5 minutes before | Reminder SMS |
| 10 minutes after start | Late-joiner SMS |

**Day-of SMS volume is solid.** The problem is 3-day and 2-day out messages are sending content, not building anticipation or urgency.

---

## Sequence Diagnosis: Why Show Rate is 20.14%

### Root Cause #1 — Emails are training passive consumption, not attendance
- 6 of 9 emails give them something to do OTHER than show up
- Each YouTube link, Skool invite, or free gift reduces the perceived exclusivity of the live webinar
- Fix: Rewrite nurture emails to build *anticipation* for what's being revealed on the webinar — not hand out free value beforehand

### ~~Root Cause #2~~ — RESOLVED: Live-only incentive ✓
- **Confirmed: a live-only incentive EXISTS.** This is no longer a root cause.
- Do not add a new incentive — one is already in place. Verify it is prominently communicated in the sequence.

### ~~Root Cause #3~~ — RESOLVED: No replay confirmed ✓
- **Confirmed: leads are explicitly told there is no replay.** Urgency from scarcity is already in place.
- This is a strength of the current setup — do not introduce a replay or soften this message.

### Root Cause #4 — 3-day and 2-day SMS sending to external platforms
- Sending them to YouTube and Skool 3-2 days before the webinar is a distraction, not a reminder
- These slots should be used to: remind them of the date/time, tease what they'll learn, amplify the cost of missing it

---

## Show Rate Fix Plan

### Phase 1: Immediate (This Week)
1. **Monitor new email sequence** — A new pre-webinar email sequence was installed 2026-03-26. Do NOT rewrite it. Track show rate on the next webinar to measure impact.
2. **Rewrite 3-day and 2-day SMS** — Replace content links (YouTube/Skool) with: date/time reminder + teaser of what's being revealed + urgency. This is the remaining active fix.
3. ~~Replay~~ — **DONE: No replay already confirmed to leads** ✓
4. ~~Live-only bonus~~ — **DONE: Live-only incentive already confirmed** ✓

### Phase 2: Test and Track
5. **Track show rate per cohort** — After each change, measure show rate in Looker Studio
6. **A/B test subject lines** on the most critical reminder emails (day-before and day-of)
7. **Track email open rate** — If opens are low, deliverability may also be a problem here

### Target: 20.14% → 40%+ show rate

---

## Revenue Math (Per Month)
| Scenario | Webinars/mo | Show Rate | Attendees/mo | Closes/mo | Revenue | Kaua's Take |
|----------|------------|-----------|-------------|-----------|---------|-------------|
| Current | 2 (bi-weekly) | 20.14% | ~504 | ~14–15 | ~$100K | ~$12,500 |
| Go weekly only | 4 | 20.14% | ~1,008 | ~28–30 | ~$200K | ~$25,000 |
| Go weekly + 30% show rate | 4 | 30% | ~1,500 | ~44 | ~$308K | ~$38,500 |
| Go weekly + 40% show rate | 4 | 40% | ~2,000 | ~58 | ~$410K | ~$51,000 |

**Critical insight:** $300K only requires 30% show rate at weekly cadence — not 40%. That's a 10-point improvement from 20%, not 20. Far more achievable in Q2.

**The path:** Fix sequence → go weekly → $300K is done. Scale ads after that to push past it.

## Key Metrics to Track Weekly
| Metric | Current | Target |
|--------|---------|--------|
| Webinar show rate | 20.14% | 40%+ |
| Registrants per webinar | 1,000–1,500 | maintain/grow |
| CPL (cost per registrant) | [to fill] | — |
| Cost per attendee | [to fill] | — |
| Attendee → close rate | 44% | maintain/improve |
| Primary offer (% of closes at $7K) | majority | — |
| Ad spend | $350/day × 7-day burst = $2,450/webinar (~$9,800/mo at weekly) | — |

## ICP — Who We're Targeting

### Demographics
- **Age:** 35–55 (mid to late career)
- **Income:** $100K+ annual salary or significant liquid capital
- **Profile:** High-earning professionals, executives, serial entrepreneurs
- **Mindset:** Skeptical of get-rich-quick. Values systems, unit economics, ownership. NOT a passive income dreamer.

### Psychographics — Why They Buy
| Driver | Notes |
|--------|-------|
| Ownership | Shifting from trading time for money → owning assets that earn without them |
| Efficiency | Wants to skip trial-and-error via a proven system |
| Legacy | Building something that lasts 30+ years |
| Exit potential | Sees books as real-world assets with a 3–4x sellable multiple |
| Platform trust | Trusts the Amazon ecosystem |
| AI as enabler | AI lowers the barrier to entry — makes publishing feel accessible |
| Predictability | Wants cashflow they can count on, not hype |

### Pain Points
- Time-consuming job, no personal time (for family, etc.)
- Trading time for money with no scalability
- Tried before, failed — afraid of wasting more time/money
- No clear roadmap — wants to avoid guessing

### Buying Triggers (What Converts Them)
1. **Ownership shift** — "stop trading hours, start owning assets"
2. **Efficiency** — skip the trial-and-error phase with a proven system
3. **Legacy framing** — build something that lasts
4. **Exit potential** — sell the business for 3–4x
5. **Early mover advantage** — position them as capturing the AI wave now
6. **Time protection** — "we've built infrastructure for busy professionals to protect your time and capital"
7. **Predictable path** — clear roadmap to success, not another experiment

### What They Want (Priority Order)
1. Systems and clear roadmap (highest resonance)
2. Predictable / recurring cashflow
3. Time freedom
4. Scalability
5. Tangible, sellable asset (exit multiple)
6. 1-on-1 support
7. Long-term business

### Messaging Rules
- Lead with **time efficiency** and **asset ownership** — NOT "make money"
- Use phrases like: "build a sellable asset," "own assets that earn for you," "protect your time and capital"
- Avoid hype language — they filter it out immediately
- Frame the program as a **high-level transition for professionals**, not a side hustle
- Position AI as the reason the "heavy lifting" is done — not as a gimmick
- The dream outcome: *"Transition from the professional grind to owning a scalable, semi-passive AI publishing portfolio"*

### System Name (Working)
- AI Publishing Portfolio System
- The 90-Day AI-Powered Publishing Portfolio System/Roadmap
- The Professional 90-Day AI-Powered Portfolio Roadmap

### In-Market Demographic (High-Intent Targets)
High-income professionals (35–55) who are:
- Facing job displacement OR burnout
- Actively researching passive income / business diversification
- Interested in AI tools, wealth diversification, self-publishing
- NOT casually browsing — actively looking for a scalable business model

---

## Notes & Decisions
- 2026-03-25: Show rate diagnosed — core issue is nurture-heavy pre-webinar sequence undermining urgency
- 2026-03-25: Offer structure documented (5 tiers: $1.5K / $4K / $7K / $12K / $15K)
- 2026-03-26: New pre-webinar email sequence installed — do NOT rewrite yet. Monitor show rate on next webinar.
- 2026-03-26: Live-only incentive confirmed exists ✓
- 2026-03-26: No replay — confirmed leads are explicitly told this ✓
- 2026-03-26: Remaining active issue: 3-day/2-day SMS slots still sending YouTube/Skool content

## Cross-References
- [Show Rate Playbook](../../../.brain/domains/operations/OPS-SHW-001_show-rate-playbook.md)
- [Ryan Edison — Rewire Elite](ryan-rewire-elite.md)
- [Business Context](../business-context.md)
