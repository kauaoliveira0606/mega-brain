# Email Deliverability Master Guide — Kit (ConvertKit)
**Last Updated:** 2026-03-30
**Scope:** Kit (formerly ConvertKit) — technical setup, sender reputation, list hygiene, content, warm-up, and monitoring
**Applies To:** Tommi (PublishingOS), Ryan Edison (Rewire Elite Performance), any future email-heavy clients

---

## Table of Contents
1. [What Deliverability Actually Means](#1-what-deliverability-actually-means)
2. [Kit's Infrastructure — What You're Working With](#2-kits-infrastructure--what-youre-working-with)
3. [Technical Setup — Authentication (SPF, DKIM, DMARC, BIMI)](#3-technical-setup--authentication-spf-dkim-dmarc-bimi)
4. [Custom Sending Domain Setup in Kit](#4-custom-sending-domain-setup-in-kit)
5. [Sender Reputation — How It Works & How to Build It](#5-sender-reputation--how-it-works--how-to-build-it)
6. [List Hygiene — The Single Biggest Lever](#6-list-hygiene--the-single-biggest-lever)
7. [Content & Copy Best Practices](#7-content--copy-best-practices)
8. [Email Warm-Up Strategy](#8-email-warm-up-strategy)
9. [Monitoring Tools](#9-monitoring-tools)
10. [Diagnosing Problems — Are Emails Going to Spam?](#10-diagnosing-problems--are-emails-going-to-spam)
11. [Kit Dedicated IP vs. Shared IP](#11-kit-dedicated-ip-vs-shared-ip)
12. [Blacklist Detection & Removal](#12-blacklist-detection--removal)
13. [Gmail & Yahoo 2024 Sender Requirements](#13-gmail--yahoo-2024-sender-requirements)
14. [Kit-Specific Known Issues & Limitations](#14-kit-specific-known-issues--limitations)
15. [Priority Action Checklist](#15-priority-action-checklist)

---

## 1. What Deliverability Actually Means

Deliverability = the percentage of your emails that land in the **inbox** (not spam, not promotions, not lost).

Global average inbox placement: **~84%** (Validity 2024 Benchmark). That means 1 in 6 emails never reaches the inbox industry-wide. Kit's 2024 tested rate was ~81–82% inbox placement, with ~14% landing in spam.

Mailbox providers (Gmail, Microsoft, Yahoo) ask three questions about every email:
1. Is this message **safe**? (Authentication — SPF, DKIM, DMARC)
2. Is it **wanted** by most recipients? (Sender reputation — complaint rate, engagement rate)
3. Is it wanted by **this specific recipient**? (Individual engagement history)

All three must be answered correctly or the email gets filtered.

---

## 2. Kit's Infrastructure — What You're Working With

- Kit uses **Mailgun** as its underlying mail infrastructure (servers in Illinois and Virginia)
- Data stored on **AWS** with multiple global server locations
- By default, all senders share **shared IP pools** managed by Kit's Deliverability & Compliance team
- Kit provides: SPF alignment, DKIM signing, DMARC pass-through, authentication wizard, re-engagement templates
- Kit does NOT provide: deliverability dashboard, built-in spam testing, bot-click filtering, Apple Mail open filtering

**Known platform weakness:** Kit's spam placement rate in 2024 testing was ~14.54% — higher than ideal. The platform is solid for smaller senders but has reported consistency issues for larger lists.

---

## 3. Technical Setup — Authentication (SPF, DKIM, DMARC, BIMI)

### The 2024–2025 Mandate

As of 2024, Gmail and Yahoo **require** for bulk senders (5,000+ emails/day):
- SPF record published
- DKIM signing
- DMARC record (minimum p=none, but p=quarantine or p=reject strongly recommended)
- One-click List-Unsubscribe header (RFC 8058)
- Spam complaint rate below 0.3% (target: below 0.1%)

As of May 2025, **Microsoft (Outlook, Hotmail, Live)** also enforces these requirements. Non-compliant bulk senders get rejected.

Fully authenticated senders are **2.7x more likely** to reach the inbox than unauthenticated senders.

### SPF (Sender Policy Framework)
- A DNS TXT record that specifies which IP addresses/hostnames can send email from your domain
- Tells receiving servers: "these are the only servers authorized to send as @yourdomain.com"
- Example record: `v=spf1 include:spf.convertkit.com ~all`
- Only one SPF record per domain. If you use multiple ESPs, combine them: `v=spf1 include:spf.convertkit.com include:sendgrid.net ~all`
- `~all` = soft fail (recommended for most). `-all` = hard fail (more aggressive)

### DKIM (DomainKeys Identified Mail)
- Uses cryptographic keys to sign outgoing emails
- The signature travels with the email; receiving servers verify it against a public key in your DNS
- Kit generates this for you when you set up a Verified Sending Domain
- Record type: CNAME, typically pointing to a Kit-managed key
- If DKIM fails = email is unsigned = higher spam probability

### DMARC (Domain-based Message Authentication, Reporting & Conformance)
- Builds on top of SPF and DKIM
- Tells receiving servers what to do when an email fails SPF or DKIM checks
- Also sends you reports on email authentication results
- Policy levels:
  - `p=none` — monitor only, no action (start here)
  - `p=quarantine` — failed emails go to spam
  - `p=reject` — failed emails are rejected outright (strongest protection)
- Example record: `v=DMARC1; p=quarantine; rua=mailto:dmarc@yourdomain.com; pct=100`
- **Critical:** DMARC alignment requires the "From" domain to match the SPF or DKIM signing domain
- Best practice path: Start at p=none, monitor reports for 30–60 days, move to p=quarantine, then p=reject
- Only one DMARC record per domain

### BIMI (Brand Indicators for Message Identification)
- The newest layer — displays your logo next to emails in Gmail, Yahoo, Apple Mail
- Requires: SPF + DKIM + DMARC (enforced at p=quarantine or p=reject), SVG logo file, Verified Mark Certificate (VMC)
- DNS record: `default._bimi.yourdomain.com` → `v=BIMI1; l=[logo URL]; a=[VMC URL]`
- BIMI adoption grew 28% from May 2024 to Jan 2025
- Benefits: higher brand recognition, improved open rates, trust signal
- Not required, but worth implementing for established sending domains

---

## 4. Custom Sending Domain Setup in Kit

### Why You Need This
Without a verified sending domain, Kit sends emails using Kit's own domain in the return-path and DKIM signature. This means your sender reputation is tied to Kit's shared infrastructure, not your own domain. Setting up a Verified Sending Domain (VSD) transfers that reputation control to you.

**What changes when you activate VSD:**
- Return-path uses your domain
- DKIM signs with your domain
- SPF authenticates with your domain
- DMARC validation passes for your domain

### Setup Steps

**Method 1 — Automatic (Recommended):**
1. Kit Dashboard → Account Name (top right) → Settings
2. Click "Email" in left sidebar
3. Under "Verified Sending Domains" → click "Set up your Verified Sending Domain"
4. Enter the domain or subdomain to verify
5. Select "Set this up for me"
6. Kit uses **Entri** integration to auto-detect your DNS provider
7. Authenticate with your DNS provider credentials
8. System configures records automatically
9. Click "Validate" — wait several minutes for DNS propagation

**Method 2 — Manual:**
1. Follow steps 1–4 above
2. Copy the two CNAME records Kit provides:
   - One starting with `ckespa` (SPF record)
   - One starting with `dkim` (DKIM record)
3. Log into your DNS provider (GoDaddy, Cloudflare, Namecheap, etc.)
4. Add both as CNAME records
5. Note: Some DNS providers require the truncated host value (e.g., `ckespa` not `ckespa.yourdomain.com`)
6. Return to Kit and click "Validate"
7. Look for "Domain validation successful!" confirmation

### Critical Warnings Before Activating

1. **Temporary open rate drop is normal** — mailbox providers recalculate your domain reputation from scratch. Can take 2–3 weeks to normalize
2. **Warm up through engaged subscribers first** — do not blast your full list immediately after switching
3. **Suppress cold subscribers for ~2 weeks** during the transition
4. **Do not make other major changes** during the transition period — mailbox providers need a stable baseline to recalibrate
5. **Subdomain option** — you can use `mail.yourdomain.com` or `news.yourdomain.com` instead of your root domain to isolate marketing email reputation from other sending

### DMARC After VSD Setup
Once you have SPF and DKIM configured through Kit, add a DMARC record manually through your DNS provider. Kit does not automatically add DMARC. Start with p=none and monitor.

---

## 5. Sender Reputation — How It Works & How to Build It

Think of sender reputation like a credit score for your email domain. Gmail, Yahoo, and Microsoft all maintain it independently. The primary driver is **subscriber engagement**.

### What Builds Reputation
- High open rates (above 20% is solid)
- High click rates
- Replies to emails (strong positive signal)
- Low spam complaint rates (target: below 0.1%)
- Low hard bounce rates (target: below 2%)
- Consistent sending cadence (minimum 1x/month to maintain reputation)

### What Destroys Reputation
- High spam complaint rates (above 0.3% = danger zone)
- High hard bounce rates from invalid addresses
- Sending to purchased/rented lists
- Sudden spikes in sending volume (even if legitimate)
- Long gaps in sending followed by large blasts
- Low engagement from large unengaged segments
- Spam trap hits (old abandoned addresses re-purposed as traps)

### Engagement as a Signal
Modern mailbox providers (especially Gmail) use engagement signals beyond just opens. They track:
- Whether recipients move emails from spam to inbox
- Whether recipients reply
- Whether recipients click
- How long they stay on the email

Replies are the strongest positive signal. Include CTAs asking subscribers to reply ("hit reply and let me know X").

### Consistent Volume = Stable Reputation
Do not send 50,000 emails one week and 5,000 the next. Volume spikes trigger spam filters even from trusted senders. Ramp up slowly, ramp down slowly.

---

## 6. List Hygiene — The Single Biggest Lever

A list of 5,000 engaged subscribers will outperform a list of 50,000 cold ones every single time. Unengaged subscribers are not neutral — they actively damage your sender score.

### Kit's Definition of Cold Subscribers
- Active >90 days: not opened or clicked in **90 days** = cold
- Active <90 days: not opened or clicked in **30 days** = cold

### Kit's Built-In Cleaning Tools

**Automatic List Cleaning:**
- Targets new subscribers only
- Monitors first 180 days after subscription
- If no opens in 180 days → sends 2-email re-engagement sequence
- If no opens 10 days after last re-engagement email → auto-unsubscribes

**Ad Hoc List Cleaning (All Cold Subscribers):**
- Requires manual trigger
- Tag cold subscribers via bulk actions
- Runs confirmation link mechanism
- Non-respondents auto-unsubscribed after 1 week
- Can be run on-demand, Kit recommends every few months

### Manual 5-Step Cleaning Process

**Step 1:** Create a "Cold Subscriber" tag
**Step 2:** Set up automation triggered by link click (tag as "Warmed Subscriber," remove "Cold Subscriber")
**Step 3:** Write 3 re-engagement emails spaced at your normal send frequency
**Step 4:** After campaign ends — export cold list as backup, then bulk delete non-reengaged
**Step 5:** Downgrade your Kit plan tier if subscriber count drops significantly (saves money)

### Import Rules
- Only import subscribers who gave **direct permission** to receive marketing from you
- No purchased lists. No rented lists. No scraped lists.
- Use double opt-in where possible — filters fake signups, bots, and mistyped addresses
- Add reCAPTCHA to sign-up forms to block bot signups

### Bounce Management
- Hard bounces (invalid address) = remove immediately
- Soft bounces (full inbox, temp issue) = remove after 3–5 consecutive soft bounces
- Kit handles this automatically for most cases, but audit your bounce report quarterly

---

## 7. Content & Copy Best Practices

### Spam Filter Triggers to Avoid
- ALL CAPS subject lines
- Excessive exclamation points!!!
- Spam trigger words: "free," "buy now," "click here," "guaranteed," "limited time," "act now," "you've been selected"
- Heavy image-to-text ratio (image-only emails get filtered)
- Invisible text or excessive white space
- URL shorteners (bit.ly, tinyurl) — they obscure destination and flag spam filters
- Misleading subject lines that don't match email content

### What Works
- Conversational, plain-text-style emails (looks human, not broadcast)
- Clear sender name that subscribers recognize (e.g., "Tommi from PublishingOS" not just "PublishingOS")
- Consistent From name and email address
- Short, specific subject lines
- Personalization tokens (first name minimum)
- Direct links, no redirects, no link shorteners
- Clear unsubscribe link (required by law, and Kit adds this automatically)

### Text-to-Image Ratio
- Aim for minimum 60% text to 40% image
- Pure image emails get filtered by SpamAssassin and similar tools
- Even if images load fine visually, spam filters scan the code

### Subject Line A/B Testing
Kit's built-in A/B testing for subject lines should be used on every broadcast above 1,000 subscribers. Test one variable at a time (subject line, not subject + send time simultaneously).

### Resend to Unopens
Kit has a "Resend to Unopens" feature for broadcasts. Use it 3–5 days after the first send with a different subject line. This typically adds 20–30% more opens to a campaign without any list growth.

---

## 8. Email Warm-Up Strategy

### When You Need to Warm Up
- New domain you've never sent email from
- Domain that's been inactive for 3+ months
- After switching from one ESP to another
- After activating a Verified Sending Domain in Kit
- After getting removed from a blacklist

### Foundation Requirements (Before Sending Anything)
1. SPF record published
2. DKIM configured and signing
3. DMARC record published (p=none minimum)
4. List of highly engaged subscribers ready (clicked or opened within last 30 days)

### Volume Ramp Schedule (New Domain)

| Week | Daily Volume | Target Audience |
|------|-------------|-----------------|
| 1 | 50–100 | Most engaged only (clicked in last 15 days) |
| 2 | 200–300 | Clicked in last 30 days |
| 3 | 500–750 | Opened in last 30 days |
| 4 | 1,000–2,000 | Opened in last 60 days |
| 5–6 | 5,000–10,000 | Opened in last 90 days |
| 7+ | Full list (ramp 20%/week) | Full engaged list |

Total timeline to full volume: **4–8 weeks** depending on target volume.

### Engagement-First Approach (Modern Standard)
2024–2025 mailbox providers evaluate **quality of engagement**, not just volume. Sending 20 emails that generate 10 replies is a stronger trust signal than sending 500 emails with zero engagement.

During warm-up, actively encourage:
- Replies (ask a direct question)
- Moving emails from promotions to primary (first welcome email should include instructions)
- Whitelist/contact saving

### Kit-Specific Warm-Up After VSD Activation
Per Kit's own documentation:
1. Send to highly engaged first (clicked recently)
2. Suppress cold subscribers for ~2 weeks during transition
3. Wait 2–3 weeks for reputation to stabilize before assessing results
4. Avoid making other changes during this window

---

## 9. Monitoring Tools

### Google Postmaster Tools
**URL:** https://www.gmail.com/postmaster/
**Cost:** Free
**What it monitors:**
- Domain reputation (Low / Medium / High / Very High)
- IP reputation
- Spam complaint rate (from Gmail users)
- Authentication pass rates (SPF, DKIM, DMARC)
- Delivery errors
- Encrypted traffic percentage
- Feedback loop for specific campaigns

**Setup:**
1. Go to gmail.com/postmaster
2. Log in with Google account
3. Add your sending domain
4. Verify ownership by adding a TXT record to your DNS
5. Data appears after you send enough volume (~100+ emails to Gmail addresses)
6. Best utility at 5,000+ daily emails to Gmail

**Key limitation:** Only tracks personal @gmail.com/@googlemail.com accounts — not Google Workspace (business Gmail) accounts.

**What to watch:** Spam rate graph is the most critical. If it trends above 0.1%, take action immediately. Domain reputation dropping from High to Medium is an early warning sign.

### MXToolbox
**URL:** https://mxtoolbox.com
**Cost:** Free (basic), paid (monitoring)
**What it does:**
- Checks domain/IP against 100+ email blacklists
- Domain health check (DNS, MX records, SPF, DKIM, DMARC)
- SMTP diagnostics
- MX Reputation Score

**How to use:**
1. Go to mxtoolbox.com/blacklists.aspx
2. Enter your sending domain or IP
3. Run check against all major blacklists
4. If listed anywhere, see delisting instructions below

### mail-tester.com
**URL:** https://www.mail-tester.com
**Cost:** Free (3 tests/day free, paid unlimited)
**What it does:** Scores your email 1–10 based on:
- Authentication records (SPF, DKIM, DMARC)
- Content analysis (spam trigger words, HTML quality)
- Sending IP reputation
- Blacklist status
- SpamAssassin score

**How to use:**
1. Go to mail-tester.com
2. Copy the unique test email address shown
3. Send a real email from Kit to that address (use your actual broadcast template)
4. Click "Check your score"
5. Review detailed breakdown — fix each flagged issue
6. Target score: 10/10

**Pro tip:** Send the exact email you're about to broadcast (same content, same template) — the test reflects real-world deliverability for that specific email.

### GlockApps
**URL:** https://glockapps.com
**Cost:** Freemium
**What it does:** Inbox placement testing across all major ISPs (Gmail, Outlook, Yahoo, Apple Mail, etc.) — shows whether you land in primary, promotions, or spam for each provider

### MailReach Spam Test
**URL:** https://www.mailreach.co/email-spam-test
**Cost:** Free
**What it does:** Checks inbox placement across Google, Microsoft, Yahoo using real mailboxes

---

## 10. Diagnosing Problems — Are Emails Going to Spam?

### Step-by-Step Diagnosis

**Step 1: Run mail-tester.com**
Send a test email, get your score. If below 8/10, you have a technical problem to fix first.

**Step 2: Check MXToolbox**
Verify you're not on any blacklists. Check SPF, DKIM, DMARC are all passing.

**Step 3: Check Google Postmaster Tools**
Look at spam complaint rate and domain reputation. If reputation is "Low" or complaint rate is above 0.1%, you have a list quality problem.

**Step 4: Check your bounce report in Kit**
High hard bounce rate = bad list quality. Remove invalid addresses.

**Step 5: Segment and test**
Send a small test to your most engaged segment (opened in last 30 days). If that segment has good open rates but your full list doesn't — the problem is list hygiene, not technical setup.

**Step 6: Ask subscribers to whitelist you**
In your next email (or onboarding sequence), ask subscribers to add your from-address to their contacts/whitelist. This is the strongest deliverability signal you can trigger from subscriber behavior.

### Common Causes of Low Open Rates in Kit
1. Not using a Verified Sending Domain (using Kit's domain instead of yours)
2. Sending to cold, unengaged subscribers
3. Subject lines triggering spam filters
4. High complaint rate from uninterested subscribers
5. Hard bounces accumulating from bad list data
6. Not sending consistently (gaps in cadence hurt reputation)
7. Bot clicks inflating engagement metrics (Kit does not filter these, so your "open rate" may look fine while real opens are much lower)

---

## 11. Kit Dedicated IP vs. Shared IP

### Default: Shared IP Pool
All Kit accounts by default send from shared IP pools. Kit's Deliverability & Compliance team monitors these IPs. On shared IPs, you get a "cushion" from other senders — one bad sender doesn't tank your deliverability alone.

### Dedicated IP
**Cost:** $250/month
**Minimum volume requirement:** 150,000 messages/week (minimum to sustain the IP's reputation)
**Contact:** Kit support to request

**Advantages:**
- Full control of your sending reputation
- Isolated from other senders' behavior
- Better long-term deliverability if you maintain your list well

**Disadvantages:**
- Your bad practices have immediate, direct impact
- Requires sustained high volume to maintain warm reputation
- If your list is dirty or engagement drops, you feel it immediately — no cushion

**Verdict for most clients:** Shared IP is the right call unless sending 150k+ emails/week AND your list is clean with strong engagement. For Tommi and Ryan at current scale, shared IP is fine. Focus on list hygiene first.

---

## 12. Blacklist Detection & Removal

### How to Check
1. **MXToolbox** → mxtoolbox.com/blacklists.aspx → enter domain or sending IP
2. **Google Postmaster Tools** → domain reputation drop is a leading indicator
3. **mail-tester.com** → will flag if your IP is listed

### Major Blacklists to Know
- **Spamhaus (SBL, XBL, PBL)** — most impactful, used by majority of ISPs
- **Barracuda (BRBL)** — widely used by enterprise mail servers
- **SpamCop** — aggressive, but most ISPs weigh it lightly
- **Microsoft SNDS** — for Microsoft/Outlook deliverability specifically
- **Sender Score (Validity)** — reputation scoring, not strictly a blacklist but checked widely

### Removal Process

**Step 1: Fix the root cause first**
Before requesting removal, resolve the issue that caused listing:
- Reduce complaint rate (clean list, improve content)
- Remove invalid addresses causing bounces
- Verify you're not sending to spam traps
- Ensure SPF/DKIM/DMARC are all configured

**Step 2: Request delisting**
- Spamhaus: go to spamhaus.org and look up your IP/domain for removal form
- Barracuda: use their lookup at barracudacentral.org/lookups
- Microsoft: use their delist portal at sender.office.com
- Include a clear explanation of the root cause and specific steps taken to fix it
- Timeline: 24 hours to several days depending on blacklist operator

**Step 3: Monitor after removal**
Run MXToolbox weekly for 30 days after delisting to confirm you haven't been relisted.

**If on Kit shared IP and listed:**
Contact Kit support. Since you're on a shared IP, Kit's team handles this — it's partially their problem too.

---

## 13. Gmail & Yahoo 2024 Sender Requirements

These are not optional. Non-compliance = rejected email.

### Requirements for Bulk Senders (5,000+ emails/day to Gmail/Yahoo)

| Requirement | Standard | Notes |
|-------------|----------|-------|
| SPF | Required | Published DNS TXT record |
| DKIM | Required | 1024-bit minimum, 2048-bit recommended |
| DMARC | Required | p=none minimum |
| One-click unsubscribe | Required | RFC 8058 compliant, honor within 48 hours |
| Spam complaint rate | Below 0.3% | Target below 0.1% |
| Valid From header | Required | Domain must match authentication |

### Microsoft 2025 Requirements (Outlook, Hotmail, Live)
Same requirements as Gmail/Yahoo, enforced as of May 5, 2025.

### Kit's Compliance Status
Kit automatically handles:
- DKIM signing (once VSD is set up)
- SPF alignment (once VSD is set up)
- Unsubscribe links in every email footer

Kit does NOT automatically set up:
- DMARC (you must add this to your DNS manually)
- BIMI
- Spam complaint rate monitoring (use Google Postmaster Tools separately)

---

## 14. Kit-Specific Known Issues & Limitations

### No Deliverability Dashboard
Kit does not provide a real-time deliverability dashboard. You cannot see inbox placement rates natively. Use Google Postmaster Tools and mail-tester.com to fill this gap.

### Bot Click Inflation
Kit does not filter automated bot clicks from engagement metrics. Email security scanners (like Microsoft's Safe Links) register as "opens" and "clicks." This means your open rates may look higher than actual human engagement. Don't make major decisions solely based on Kit's open rate numbers — cross-reference with reply rates and actual revenue impact.

### Apple Mail Privacy Protection
Apple Mail hides real opens by pre-loading tracking pixels. Kit does not automatically filter Apple Mail opens from engagement metrics. Your open rate may be inflated by MPP.

### Deliverability Performance (2024 Data)
- Inbox placement: ~81–82%
- Spam folder: ~14–15%
- Lost/missing: ~4%
- This is below-average for top ESPs but acceptable for most small-to-mid senders

### Cold Subscriber Filter Has Limits
Kit's native cold subscriber detection (90-day window) only catches part of the problem. Invalid addresses, spam traps, and role-based addresses (info@, admin@) get through. Consider running your list through a third-party validator (like Clearout, ZeroBounce, or NeverBounce) annually.

---

## 15. Priority Action Checklist

### For a New Kit Account or Client Onboarding

**Technical (do first):**
- [ ] Set up Verified Sending Domain in Kit
- [ ] Add DMARC record to DNS (p=none to start)
- [ ] Verify SPF, DKIM, DMARC passing via mail-tester.com (target 10/10)
- [ ] Add domain to Google Postmaster Tools
- [ ] Check domain against MXToolbox blacklists

**List Hygiene:**
- [ ] Audit import source — confirm all subscribers opted in directly
- [ ] Enable double opt-in on all Kit forms
- [ ] Add reCAPTCHA to all opt-in forms
- [ ] Run list through third-party email validator if list is older than 6 months
- [ ] Set up Kit's Automatic List Cleaning automation
- [ ] Schedule quarterly Ad Hoc cold subscriber cleanup

**Warm-Up:**
- [ ] If new domain or domain with <90 days sending history, follow volume ramp schedule (Section 8)
- [ ] Send first 2 weeks to engaged-only segment

**Content:**
- [ ] Remove all link shorteners from email templates
- [ ] Verify text-to-image ratio is above 60% text
- [ ] Add "reply to this email" CTA to every broadcast
- [ ] Add whitelist instructions to welcome email
- [ ] Test subject line for spam triggers before every send

**Ongoing (Monthly):**
- [ ] Check Google Postmaster Tools spam rate and domain reputation
- [ ] Run mail-tester.com test monthly
- [ ] Check MXToolbox blacklist status
- [ ] Review bounce report and remove hard bounces
- [ ] Run re-engagement sequence on cold subscribers
- [ ] Keep complaint rate below 0.1%

---

## Sources

- [Kit Deliverability Help Center](https://help.kit.com/en/collections/1446326-deliverability)
- [Kit Deliverability 101](https://help.kit.com/en/articles/3172555-deliverability-101)
- [Kit Verified Sending Domain Setup](https://help.kit.com/en/articles/2502558-verify-your-domain-to-optimize-your-deliverability)
- [Kit Pre-VSD Setup Considerations](https://help.kit.com/en/articles/9176509-what-you-should-know-before-setting-up-a-verified-sending-domain)
- [Kit Dedicated IP Guide](https://help.kit.com/en/articles/3088369-what-you-should-know-about-switching-to-a-dedicated-ip)
- [Kit List Cleaning Guide](https://help.kit.com/en/articles/5268661-cleaning-and-managing-your-list)
- [ConvertKit Deliverability Best Practices — Warmy.io](https://www.warmy.io/blog/convertkit-deliverability-not-working-improve-email-deliverability/)
- [ConvertKit SPF/DKIM Setup — Warmy.io](https://www.warmy.io/blog/convertkit-spf-dkim-dmarc-setup-step-by-step-guide/)
- [ConvertKit Emails Going to Spam Fix — InboxAlly](https://www.inboxally.com/blog/convertkit-emails-going-to-spam-and-how-to-fix-it)
- [ConvertKit Spam Rate Guide — Mailmodo](https://www.mailmodo.com/guides/convertkit-spam/)
- [Kit Review — EmailToolTester](https://www.emailtooltester.com/en/reviews/convertkit/)
- [ConvertKit 2024 Deliverability Report — EmailDeliverabilityReport.com](https://www.emaildeliverabilityreport.com/en/deliverability/convertkit/2024/)
- [Email Deliverability Best Practices 2025 — Braze](https://www.braze.com/resources/articles/guide-to-2024-email-deliverability-updates-what-to-expect-from-gmail-and-yahoo-mail)
- [State of Email Deliverability 2025 — Mailgun](https://www.mailgun.com/blog/deliverability/state-of-deliverability-takeaways/)
- [Email Authentication Protocols 2025 — Email on Acid](https://www.emailonacid.com/blog/article/email-deliverability/email-authentication-protocols/)
- [Email Authentication Best Practices 2025 — 1827 Marketing](https://1827marketing.com/smart-thinking/email-deliverability-in-2025-new-rules-higher-standards-and-what-b2b-marketers-should-do/)
- [Domain Warm-Up Guide — Mailgun](https://www.mailgun.com/blog/deliverability/domain-warmup-reputation-stretch-before-you-send/)
- [Email Domain Warm-Up 2025 — Omnisend](https://www.omnisend.com/blog/warm-up-email-domain/)
- [Google Postmaster Tools Setup — Google](https://support.google.com/a/answer/9981691)
- [Google Postmaster Tools Guide — Mailtrap](https://mailtrap.io/blog/google-postmaster-tools/)
- [mail-tester.com](https://www.mail-tester.com/)
- [MXToolbox Blacklist Check](https://mxtoolbox.com/blacklists.aspx)
- [GlockApps Inbox Testing](https://glockapps.com/spam-testing/)
- [Email Blacklist Removal Steps — Warmy.io](https://www.warmy.io/blog/email-domain-ip-blacklist-removal-steps-to-delist-your-ip/)
- [One-Click Unsubscribe RFC 8058 — Mailgun](https://www.mailgun.com/blog/deliverability/what-is-rfc-8058/)
- [One-Click Unsubscribe 2024 Requirements — SocketLabs](https://www.socketlabs.com/blog/2024-is-the-year-of-the-one-click-list-unsubscribe/)
- [BIMI Guide 2025 — MailReach](https://www.mailreach.co/blog/brand-indicators-for-message-identification)
- [ConvertKit List Cleaning 5 Steps — Tiel Virtual Solutions](https://www.tielvirtualsolutions.com/blog/clean-convertkit-email-list)
- [ConvertKit Verified Sending Domain — NurtureKit](https://nurturekit.co/how-to-set-up-a-verified-sending-domain/)
- [Bulk Sender Requirements 2025 — Data Axle](https://www.data-axle.com/resources/blog/bulk-sender-requirements-how-to-stay-compliant/)
- [Microsoft 2025 Sender Requirements — RedSift](https://redsift.com/tools/microsoft-sender-requirements)
