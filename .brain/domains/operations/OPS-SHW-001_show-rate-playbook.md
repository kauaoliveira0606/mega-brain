# OPS-SHW-001 — Show Rate Playbook

**Domain:** Operations | **Category:** Conversion | **Status:** Active — #1 Priority

---

## The Problem
Both clients are leaking revenue at the attendance stage:
- **Tommi / PublishingOS:** Webinar registrants not showing up
- **Ryan / Rewire Elite:** Booked sales calls not being honored

No amount of ad spend fixes this. Show rate is the ceiling on everything.

---

## Part 1: Webinar Show Rate (Tommi / PublishingOS)

### Benchmark
- Industry average webinar show rate: 20-40%
- Good show rate: 40-50%
- Elite show rate: 50%+

### Lever 1: Indoctrination Sequence (Pre-Webinar)
The period between registration and webinar is where most people go cold. Fill it.

**What to send:**
- Confirmation email immediately (with calendar invite + reminder of what they'll learn)
- Day before: "Here's what to expect tomorrow" + social proof + stakes (what they lose by not showing)
- Day of (morning): "It's today" + time reminder + hook about what's being revealed
- Day of (1 hour before): Final reminder + remove friction ("here's the link, click to join")
- Day of (5 min before): SMS or push if possible — "Starting in 5 min"

**Channel mix:** Email alone is not enough. Add SMS (Close or a separate SMS tool).

### Lever 2: Lead Quality
If people are registering but don't show — ask: did they actually want to be there?
- Check CPL vs. show rate correlation — cheap leads often mean low intent
- Add one qualifying question on the registration page (raises commitment)
- Consider requiring a phone number — makes the lead more real

### Lever 3: Webinar Timing
- Test different days and times — Tuesday/Wednesday 12pm or 7pm typically win
- Same-day webinars (register and attend within hours) have higher show rates than week-out ones

### Lever 4: Show-Up Incentive
Give them a reason to be there live vs. catch the replay.
- "Exclusive bonus only for live attendees"
- Live Q&A only for attendees
- Remove or delay the replay — urgency drives attendance

### Lever 5: Replay vs. No Replay
Announcing a replay kills show rate. If you must have one, don't announce it upfront.

---

## Part 2: Sales Call Show Rate (Ryan / Rewire Elite)

### Benchmark
- Industry average call show rate: 50-70%
- Good: 70-80%
- Elite: 80%+

### Lever 1: Confirmation & Reminder Sequence
- Immediate confirmation (via Close + Calendly): What to expect, how to prepare
- 24 hours before: Reminder + "here's what we'll cover" + social proof
- 2 hours before: Final reminder via email
- 30 min before: SMS reminder (this alone can move show rate 10-15%)
- No-show: Immediate follow-up within 1 hour to rebook

### Lever 2: Pre-Call Homework
Send something for them to complete before the call:
- A short video (hosted on Wistia) about the program
- A Typeform application or pre-call questionnaire
- Makes them invest before they arrive — investment drives attendance

### Lever 3: Setter Accountability
Setters who book bad leads waste everyone's time and kill show rate stats.
- Track show rate per setter in Close/Looker Studio
- Setters below threshold get coaching or replaced
- Require setters to confirm qualification before booking (income, timeline, seriousness)

### Lever 4: Reduce Time Between Booking and Call
The longer the gap, the colder the lead.
- Ideal: same day or next day
- Maximum: 48-72 hours out
- If Calendly is showing availability 5-7 days out, tighten the booking window

### Lever 5: Skin in the Game
Make the prospect do something before the call to prove intent:
- Watch a VSL before they can book (gate the calendar behind a video)
- Complete a short application (Typeform)
- These steps filter out low-intent leads and increase show rate for those who get through

---

## Tracking (Both Offers)
Pull these weekly in Looker Studio:
| Metric | Tommi Target | Ryan Target |
|--------|-------------|-------------|
| Show rate | 45%+ | 75%+ |
| Lead → show conversion | Track | Track |
| Show → close rate | Track | Track |
| Cost per shown lead | Track | Track |

---

## Cross-References
- [CLT-PRF-001 — Ideal Client Profile](../clients/CLT-PRF-001_ideal-client-profile.md)
- [OPS-MET-001 — KPIs & Metrics](OPS-MET-001_kpis-metrics.md)
- [OPS-TEM-001 — Team Structure](OPS-TEM-001_team-structure.md)
- ISS: [Tommi file](../../../ISS/knowledge/clients/tommi-publishingos.md)
- ISS: [Ryan file](../../../ISS/knowledge/clients/ryan-rewire-elite.md)
