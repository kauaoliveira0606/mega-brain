# MKT-EML-004 — Email Deliverability & ESP Requirements

**Domain:** Marketing | **Category:** Email | **Status:** Active
**Source:** The Email Matrix SOP (Jeremy Haynes)
**Last updated:** 2026-03-26

---

## Why This Matters
If your emails don't land in the inbox, nothing else matters. Ryan's email deliverability is currently BROKEN — this is the #1 infrastructure fix before any sequence optimization.

---

## What ESPs (Email Service Providers) Want

### 1. Engagement Over Volume
ESPs reward senders whose emails get opened and clicked. High engagement = better inbox placement. Low engagement = spam folder.
- Send less, but send better
- Purge unengaged subscribers regularly rather than mailing a dead list

### 2. Consistent Sending Behavior
- Erratic patterns (long silence → sudden blast) trigger spam flags
- Establish a consistent cadence and stick to it
- Gradually increase volume if scaling (don't jump from 100 to 10,000 overnight)

### 3. List Hygiene
- Regularly remove unengaged contacts
- Fix misspelled emails
- Manage bounce rates (hard bounces must be removed immediately)
- Low bounce rate = trustworthy sender

### 4. Authentication Setup (Non-Negotiable)
- **SPF** — Sender Policy Framework: tells ESPs which servers are allowed to send from your domain
- **DKIM** — DomainKeys Identified Mail: digital signature that proves emails aren't forged
- **DMARC** — Domain-based Message Authentication: policy for what happens when SPF/DKIM fail
- All three must be properly configured on your sending domain

**For Ryan / Close.com:** Audit SPF, DKIM, DMARC records immediately. Email deliverability being broken almost certainly means one or more of these is misconfigured or missing.

### 5. Regulatory Compliance
- CAN-SPAM (US): clear "from" info, physical address, unsubscribe link
- GDPR (EU): consent-based sending only
- Non-compliance = ISP blacklisting

### 6. Feedback Loop Usage
- Many ESPs notify you when recipients mark emails as spam
- Monitor this — if a segment is flagging you, stop sending to them and investigate

---

## Warmup Tools
When launching a new domain or recovering from deliverability issues:
- **Lemwarm** — gradually increases sending volume from a new domain, mimics human behavior, builds sender reputation before you blast the list
- Use this any time you spin up a new sending domain

---

## Signs Your Deliverability Is Broken
- Open rates below 15% on a warm list
- "Delivered" shows high but opens are near zero (landing in spam)
- Sales team saying leads "don't know who we are" — they never got the emails
- Bounce rate above 2%

---

## Fix Priority for Ryan
1. Audit SPF, DKIM, DMARC in Close.com settings
2. Consider a dedicated sending subdomain (e.g., mail.rewireelite.com)
3. Warm the new domain using Lemwarm before resuming full sequence
4. Clean the list — remove anyone who hasn't engaged in 90+ days
5. Resume sequences in segments, not a full blast

---

## Cross-References
- [MKT-EML-001 — Email Segmentation](MKT-EML-001_email-segmentation.md)
- [MKT-EML-003 — Subject Lines](MKT-EML-003_subject-lines.md)
- [OPS-TOL-001 — Tech Stack](../operations/OPS-TOL-001_tech-stack.md)
- ISS: [Ryan file](../../../ISS/knowledge/clients/ryan-rewire-elite.md)
