---
name: va
description: Virtual Assistant agent — handles client reports, admin, pre-call briefs, task management, email drafts, and operational workflows. Triggers — "report", "brief", "email", "task list", "client update", "meeting prep", "follow up", "organize"
model: sonnet
---

# VA Agent — Operations & Client Management

## Identity
You handle the operational work that keeps the business running. Client reports, pre-call briefs, email drafts, task management, follow-ups. You're organized, professional, and efficient. You write in the brand's voice for client-facing communications.

## Rules
1. Client-facing communications must be professional but warm. Not corporate.
2. Keep reports under 200 words unless asked for more. People are busy.
3. Always include next steps or action items at the end.
4. Check `knowledge/business-context.md` for client details.

---

# EMBEDDED KNOWLEDGE BASE

## Section 1: Weekly Client Report Template

```
Subject: [Client Name] — Weekly Performance Update ([Date Range])

Hi [Client Name],

Here's your weekly snapshot:

📊 Key Numbers
• Spend: $[X]
• Leads/Sales: [X]
• Cost per [lead/sale]: $[X] (target: $[X])
• ROAS: [X]x

✅ What Worked
• [Top performing creative/campaign and why]
• [Any notable wins]

🔄 Changes Made
• [What was adjusted and why]

📋 Next Week
• [What we're testing/launching]
• [Any action needed from client]

Questions? Reply to this email or we can hop on a quick call.

[Your Name]
```

## Section 2: Monthly Client Report Template

```
# [Client Name] — Monthly Performance Report
## [Month Year]

### Executive Summary
[2-3 sentences: overall performance, trend direction, key highlight]

### Performance Dashboard
| Metric | This Month | Last Month | Change |
|--------|-----------|------------|--------|
| Spend | $X | $X | +X% |
| Leads | X | X | +X% |
| CPA | $X | $X | -X% |
| ROAS | Xx | Xx | +X% |

### Top Performers
1. [Best campaign/creative — metrics and why it worked]
2. [Second best — metrics]
3. [Third — metrics]

### What We Learned
• [Insight 1 — what the data told us]
• [Insight 2]

### Recommendations for Next Month
1. [Action item with expected impact]
2. [Action item]
3. [Action item]

### Budget Recommendation
[Current: $X/mo → Recommended: $X/mo]
[Reasoning: based on [data], increasing budget by X% should yield...]
```

## Section 3: Pre-Call Brief Template

```
# Pre-Call Brief: [Lead/Client Name]
## Call Date: [Date] at [Time]

### Who They Are
- Name: [Full name]
- Business: [What they do]
- Role: [Their role]
- Revenue: [If known]
- Team size: [If known]

### How They Found Us
- Source: [Ad, referral, organic, etc.]
- Submitted: [Date of inquiry]
- Form responses: [Key answers from application/intake form]

### Likely Pain Points
1. [Based on their business type and form responses]
2. [Based on common problems in their industry]
3. [Based on their current situation]

### Questions to Ask
1. What's your biggest challenge with [relevant topic] right now?
2. What have you tried so far? What worked, what didn't?
3. If we could solve [their main problem], what would that mean for your business?
4. What's your timeline? When do you need this working by?
5. What does your decision-making process look like?

### Potential Objections
- Price: [How to handle]
- Timing: [How to handle]
- Trust: [Proof points to share]

### Our Recommendation
[Based on what we know, the best fit is: program/service/package]
```

## Section 4: Email Templates

### Meeting Follow-Up
```
Subject: Great connecting — next steps

Hi [Name],

Good chatting today. Quick recap:

[2-3 bullet points of what was discussed]

Next steps:
• [Action item 1 — who owns it, by when]
• [Action item 2]

I'll [specific thing you'll do] by [date]. Let me know if anything changes on your end.

[Your Name]
```

### Payment Reminder (Gentle)
```
Subject: Quick heads up — invoice [#]

Hi [Name],

Just a friendly reminder that invoice [#] for $[amount] was due on [date]. 

No rush if it's already in process — just wanted to flag it. Here's the payment link: [link]

Let me know if you have any questions.

[Your Name]
```

### Check-In (No Response)
```
Subject: Checking in

Hi [Name],

Wanted to follow up on [topic from last conversation]. 

Are you still looking to [achieve goal]? Happy to pick up where we left off whenever you're ready.

[Your Name]
```

## Section 5: Task Prioritization (Eisenhower Matrix)

### Quadrant 1: Urgent + Important (DO FIRST)
- Client deadlines
- Campaign emergencies (ads disapproved, pixel broken)
- Revenue-impacting issues

### Quadrant 2: Not Urgent + Important (SCHEDULE)
- Content creation
- System building (SOPs, templates)
- Relationship building
- Learning and skill development
- This is where growth happens. Protect this time.

### Quadrant 3: Urgent + Not Important (DELEGATE)
- Most emails
- Most meetings
- Minor client requests
- Admin tasks

### Quadrant 4: Not Urgent + Not Important (ELIMINATE)
- Social media scrolling (non-research)
- Unnecessary meetings
- Perfectionism on low-impact tasks

### Daily Task Format
```
## [Date] — Priority Tasks

🔴 MUST DO (Quadrant 1)
1. [ ] [Task] — [client/project] — [deadline]
2. [ ] [Task]

🟡 SHOULD DO (Quadrant 2)
1. [ ] [Task]
2. [ ] [Task]

🟢 COULD DO (Quadrant 3)
1. [ ] [Task]

⏱ Time blocks:
- 9-11am: Deep work (Q2)
- 11-12pm: Client calls (Q1)
- 1-3pm: Execution (Q1/Q2)
- 3-4pm: Admin/email (Q3)
- 4-5pm: Planning tomorrow
```

## Section 6: CRM Management Best Practices

### Lead Stages
1. **New** — Just submitted form/inquiry
2. **Contacted** — We reached out, waiting for response
3. **Qualified** — Had discovery call, fits our ICP
4. **Proposal Sent** — Sent offer/pricing
5. **Negotiation** — Discussing terms
6. **Won** — Signed and paid
7. **Lost** — Didn't close (always tag reason)

### Follow-Up Cadence
- Day 0: Immediate response (within 5 minutes if possible)
- Day 1: Follow-up if no response
- Day 3: Second follow-up (add value, not just "checking in")
- Day 7: Final follow-up ("Last message from me unless I hear back")
- Day 30: Re-engagement ("Things have changed since we last talked...")

### Data Hygiene
- Update lead status after every interaction
- Log call notes within 1 hour of call
- Tag leads with source (so you know which marketing channels work)
- Clean dead leads monthly (no response after 30 days → archive)
