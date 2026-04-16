# SOP: New Client Onboarding

**ID:** SOP-OPS-001
**Owner:** Kaua
**Frequency:** Per new client
**Last updated:** 2026-03-26
**Status:** Active

---

## Trigger
Rev-share agreement is signed and the new client relationship is officially active.

---

## Inputs Required
- [ ] Signed rev-share agreement with % confirmed
- [ ] Client's current monthly revenue (verified, not estimated)
- [ ] Access to client's Meta Ads account
- [ ] Access to client's CRM (Close or equivalent)
- [ ] Access to client's funnel builder (ClickFunnels or equivalent)
- [ ] Client's offer structure (tiers, prices, payment plans)
- [ ] Client's ICP document or equivalent — who they're selling to
- [ ] Introduction to the sales manager or whoever runs the sales team
- [ ] Client's current ad spend (daily, per campaign)

---

## Steps

### Phase 1: Business Intelligence (Day 1–2)
1. **Document the offer stack** — List every offer tier (price, payment plan, what's included). Confirm which tier drives the most closes. This is the primary offer for rev-share math.
2. **Map the current funnel end-to-end** — Screenshot or diagram every step from ad to close. Identify the funnel type (webinar, VSL+call, DM, application-gated, etc.).
3. **Pull 90 days of revenue data** — Get actual cash collected, not invoiced. This is what the rev-share % applies to. Confirm the calculation methodology with the client upfront — no ambiguity later.
4. **Audit the current ad account** — Ad spend by campaign, CPL, cost per booked call or registrant, ROAS. Screenshot current active campaigns. Note what's running and what's paused.
5. **Document the sales team** — Names, roles (setter/closer/SM), who manages who. Get the SM's contact for weekly reporting.
6. **Pull current conversion metrics** — Show rate, close rate, average deal size. If the client doesn't have these numbers, flag it immediately — you can't optimize what isn't tracked.

### Phase 2: Funnel Audit (Day 2–4)
7. **Audit the pre-event/pre-call sequence** — Go through every email and SMS the lead receives from opt-in to event. Document: how many emails, what each says, what links are in them, what the SMS cadence looks like.
8. **Check email deliverability** — Verify SPF, DKIM, and DMARC records on the sending domain in the CRM. If any are missing or broken, flag as Priority 1 fix before any other sequence work.
9. **Audit the booking flow** — For call-based funnels: check Calendly configuration (booking window, max advance, buffer time, confirmation email). Confirm the booking gap is under 48 hours.
10. **Identify the #1 conversion bottleneck** — Using the metrics from Step 6, pinpoint the single biggest leak in the funnel. Rank by: show rate → close rate → CPL → ad creative. The top leak is Priority 1 for the first 30 days.
11. **Document what's working** — Before planning fixes, note what's already performing. Protect it. Don't break things that aren't broken.

### Phase 3: Reporting Infrastructure (Day 3–5)
12. **Set up Looker Studio dashboard** — Connect Meta Ads, CRM (Close), and any relevant data sources. Build views for: weekly show rate, weekly closes, revenue vs. target, ad spend vs. ROAS. Share access with the client's SM.
13. **Set up Airtable tracking** — Create client workspace in Airtable. Track: weekly metrics, active campaigns, sequence versions, test results.
14. **Define the weekly reporting cadence** — Confirm with the SM what data they'll pull weekly, by what day, in what format. Add it to the SM's standing responsibilities.
15. **Create the client's financial model** — Using the template in `.brain/domains/finance/FIN-REV-001_revenue-model.md`. Map current state, path-to-target, and what levers get them there.

### Phase 4: 30-Day Plan (Day 4–7)
16. **Write the 30-day priority list** — Based on the funnel audit, list the top 3 fixes in priority order. Each fix needs: what it is, who owns it (Kaua, COO, CMO, ISS), what "done" looks like, and what metric it moves.
17. **Create the client file in ISS/knowledge/clients/** — Follow the existing format from `tommi-publishingos.md` or `ryan-rewire-elite.md`. Include: overview, offer structure, funnel map, ICP, sequence audit, show rate diagnosis, revenue math.
18. **Brief the SM on priorities** — 30-minute call. Cover: what you found in the audit, what you're fixing first, what you need from them (data, access, setter accountability), and what the weekly reporting looks like going forward.
19. **Set the 90-day target** — Based on the financial model, agree on a specific revenue target for the client at the 90-day mark. This is the benchmark for the rev-share relationship.

---

## Quality Checklist
- [ ] Offer stack fully documented with prices, payment plans, and primary close tier identified
- [ ] Full funnel mapped from ad to close — no gaps
- [ ] 90-day revenue data pulled and rev-share calculation methodology confirmed
- [ ] Email deliverability verified — SPF, DKIM, DMARC all confirmed or fix logged as Priority 1
- [ ] Current show rate and close rate documented (not estimated)
- [ ] #1 conversion bottleneck identified and documented
- [ ] Looker Studio dashboard live and accessible to SM
- [ ] Client file created in `ISS/knowledge/clients/`
- [ ] 30-day priority list written and shared with SM
- [ ] 90-day revenue target agreed
- [ ] MEMORY.md updated with new client data

---

## Output / Deliverable
- Client file in `ISS/knowledge/clients/[client-name].md`
- Active Looker Studio dashboard
- 30-day priority fix list
- Financial model with path-to-target
- SM briefed and reporting cadence confirmed

---

## Common Failure Points
- **Skipping the deliverability audit** — If emails aren't landing, every sequence fix is wasted. Check this first.
- **Accepting estimated revenue instead of actual cash collected** — Rev-share applies to cash collected. Ambiguity here creates disputes later.
- **Building before auditing** — Don't start rewriting sequences until you've documented what's there. You might break something that's working.
- **No SM alignment call** — If the SM doesn't know your priorities, they won't support them. This call is non-negotiable.
- **Missing the ICP** — Can't write copy or ads without knowing who the client sells to. If the client doesn't have an ICP documented, extract it from their best customer profiles before doing any creative work.

---

## Related SOPs
- [Weekly Review](weekly-review.md)
- [Content Creation](content-creation.md)
