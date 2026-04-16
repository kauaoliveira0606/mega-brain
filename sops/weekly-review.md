# SOP: Weekly Business Review

**ID:** SOP-OPS-002
**Owner:** Kaua
**Frequency:** Every Monday morning (EST)
**Last updated:** 2026-03-26
**Status:** Active

---

## Trigger
Every Monday. Non-negotiable. Run this before touching any client work for the week.

---

## Inputs Required
- [ ] Looker Studio dashboards live for both clients
- [ ] Weekly data pulled from Close.com (booked calls, shows, closes, no-shows)
- [ ] Weekly Meta Ads data (spend, CPL, registrants or booked calls)
- [ ] SM's weekly report (or pull the data yourself if SM hasn't submitted)

---

## Steps

### Phase 1: Pull the Numbers (30 min)
1. **Open Looker Studio — Tommi / PublishingOS** — Pull last week's data:
   - Registrants (from Meta → ClickFunnels)
   - Show rate (attendees / registrants)
   - Attendee → booked call rate
   - Close rate and closes count
   - Ad spend for the week (if webinar week) vs. revenue
   - Note: was last week a webinar week or an off week?

2. **Open Looker Studio — Ryan / Rewire Elite** — Pull last week's data:
   - Booked calls (from VSL funnel + DM funnel separately)
   - Show rate (shows / booked)
   - Close rate and closes count
   - Revenue (cash collected, not booked)
   - Ad spend: VSL ($500/day × 7) + DM ($200/day × 7)
   - ROAS: revenue / ad spend

3. **Pull setter-level show rates** — For each setter across both clients: how many calls did they book, how many showed? Flag any setter below 50% show rate.

4. **Log numbers in MEMORY.md** — Update the show rate tables and any metrics that changed week-over-week.

### Phase 2: Diagnose (20 min)
5. **Compare to target trajectory** — Are both clients on pace for $300K by June 30? Use the path-to-target model in `.brain/domains/finance/FIN-GOL-001_financial-goals.md`. If either client is behind by more than 10%, escalate its fixes.
6. **Identify the week's biggest leak** — Where did the most revenue get lost? Show rate? Close rate? Low ad volume? One underperforming setter? Name the single biggest problem.
7. **Check show rate trend** — Is it moving in the right direction? If Tommi's show rate has been flat or declining for 2+ weeks, the sequence fixes aren't working — change the approach.
8. **Flag any new issues** — Email deliverability changes, ad account flags, creative fatigue (CTR dropping week-over-week), setter no-shows on their own accountability calls.

### Phase 3: Plan the Week (20 min)
9. **Set the week's #1 priority per client** — One thing that moves the most important metric for each client. Not a list — one thing. Write it down.
   - Tommi priority this week: ___
   - Ryan priority this week: ___

10. **Assign to the right agent or ISS team member** — If the priority is copy → CMO + ISS Copywriter. Infrastructure → COO. Sales performance → CSO. Financial modeling → CFO.

11. **Write this week's session log** — Open `memory/YYYY-MM-DD.md` for today's date. Log: metrics from this review, the week's priorities, any blockers.

### Phase 4: Sales Team Accountability (15 min)
12. **Review SM's weekly report** — Did the SM submit it? If not, chase it before 10am Monday. Check: setter show rates, closer close rates, any personnel issues flagged.
13. **Flag underperforming setters to CSO** — Any setter below 50% show rate for two consecutive weeks gets flagged. CSO runs the accountability conversation.
14. **Check no-show rebook rate** — Of all the no-shows last week, how many rebooked? If rebook rate is below 20%, the rebook sequence isn't working — flag to COO.

---

## Weekly Metrics Snapshot (Fill in each Monday)

### Tommi / PublishingOS
| Metric | Last Week | Target | Trend |
|--------|----------|--------|-------|
| Webinar show rate | | 40%+ | |
| Registrants | | 1,000–1,500 | |
| Closes | | ~44/mo | |
| Ad spend | | $2,450/webinar | |
| Revenue (if close week) | | $300K/mo | |

### Ryan / Rewire Elite
| Metric | Last Week | Target | Trend |
|--------|----------|--------|-------|
| Sales call show rate | | 75%+ | |
| Booked calls | | ~55–60/wk | |
| Closes | | ~18/wk at target | |
| VSL ad spend | | $3,500/wk | |
| DM ad spend | | $1,400/wk | |
| Revenue | | $300K/mo | |
| ROAS | | 8x+ (after fix) | |

---

## Quality Checklist
- [ ] Both client dashboards pulled and logged
- [ ] Setter-level show rates reviewed
- [ ] Both clients' trajectory vs. June 30 target assessed
- [ ] Week's #1 priority per client named (not a list)
- [ ] Priorities assigned to right agent or ISS team member
- [ ] MEMORY.md updated with new numbers
- [ ] This week's session log started in `memory/YYYY-MM-DD.md`
- [ ] SM's weekly report reviewed or chased

---

## Output / Deliverable
- Updated metrics in MEMORY.md
- Session log entry for the week
- Clear single priority per client, assigned to the right owner
- Any setter flags passed to CSO

---

## Common Failure Points
- **Skipping when "nothing changed"** — Run it anyway. That's when you miss slow drift.
- **Tracking revenue instead of show rate** — Revenue is a lagging indicator. Show rate moves first. Watch show rate weekly, revenue monthly.
- **Identifying 5 priorities instead of 1** — If everything is a priority, nothing is. Force rank and pick one per client.
- **SM report not submitted and Kaua skips the chase** — If the SM doesn't report, they're not accountable. Chase it every week without exception.
- **Not connecting the numbers to the June 30 target** — The weekly review only matters if it answers: are we on track? Run the math every week.

---

## Related SOPs
- [Client Onboarding](client-onboarding.md)
- [Content Creation](content-creation.md)
