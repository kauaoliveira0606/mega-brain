# Compound Engineering Methodology

**Owner:** Kaua + Harvey
**Applies to:** Every project, deliverable, and strategic initiative at KOconsultings
**Last updated:** 2026-03-26

---

## The Problem This Solves

Most operators work linearly. They build something, ship it, move on, and repeat the same mistakes on the next project because nothing was captured. Every engagement starts from scratch. Every new ad campaign reinvents the wheel. Every sequence rewrite ignores what worked last time.

The result: effort that doesn't compound. You put in the same energy every cycle and get roughly the same output.

Compound Engineering fixes this. It treats every project as an investment — not just in the immediate output, but in the intelligence that makes the next project faster, cheaper, and better.

---

## The Framework: 40 / 20 / 20 / 20

Every project, regardless of size, is split into four phases by time and effort allocation:

```
PLAN     ████████████████████████████████████████  40%
WORK     ████████████████████                      20%
REVIEW   ████████████████████                      20%
COMPOUND ████████████████████                      20%
```

### 40% — Plan
Think before you build. The most expensive mistakes happen when execution starts before the strategy is clear.

**What happens here:**
- Define the single job this project has to do
- Identify which .brain/ knowledge is relevant — read it before writing a single word
- Map the approach: what's the hook, the structure, the sequence of steps?
- Identify the biggest risks and failure points
- Write the brief or plan before touching any output
- Ask: what does success look like? How will we know we got it right?

**Rule:** Don't start the Work phase until the Plan phase is documented. A verbal plan is not a plan.

---

### 20% — Work
Execute the plan. Not more than the plan — the plan.

**What happens here:**
- Build the deliverable against the brief
- Follow the relevant SOP if one exists
- Stay in scope — if a new problem is discovered, log it for the next cycle. Don't scope-creep mid-execution.
- Apply the right frameworks: Direct Response (MKT-DR-001 to 005) for copy, Email Matrix (MKT-EML-001 to 005) for sequences, Show Rate Playbook (OPS-SHW-001) for funnel fixes

**Rule:** Work is fast because Plan was thorough. If Work is taking too long, the Plan phase was insufficient — stop and re-plan.

---

### 20% — Review
Validate before shipping. Not after.

**What happens here:**
- Check the output against the original single job from the Plan phase
- Run the relevant quality checklist (from the SOP or created for this project)
- Identify anything that didn't work or that could be sharper
- For copy: anti-AI check, ICP trigger check, CTA clarity check
- For systems: test the trigger, verify the sequence fires, confirm the tracking is live
- Ask: would this move the metric it was built to move?

**Rule:** Review is not a polish phase. It's a validation gate. If the output fails validation, it goes back to Work — it does not ship.

---

### 20% — Compound
Document what you learned so it makes every future project better.

**What happens here:**
- Update `.brain/` with any new patterns, decisions, or knowledge discovered during this project
- Update `MEMORY.md` with key decisions and outcomes
- Write the session log in `memory/YYYY-MM-DD.md`
- Save any high-quality outputs (copy, structures, hooks) to `ISS/knowledge/examples/`
- Update relevant SOPs if the process revealed a step that was missing or wrong
- Ask: what would we do differently? What worked better than expected? What's the reusable pattern here?

**Rule:** Compound is not optional. Skipping it means this project's intelligence dies with this project.

---

## What "Compounding" Actually Means

Compounding is not documentation for its own sake. It's the deliberate extraction of reusable intelligence from every project.

Three things get saved:

### 1. Patterns
A hook that worked. A subject line structure that got 50% open rate. A sequence order that improved show rate. These become templates in `ISS/knowledge/examples/` — not just notes, actual reusable structures the ISS agents can pull next time.

**Example:** After rewriting Tommi's pre-webinar sequence and improving show rate from 20% to 32%, the Compound phase saves the email structure, the urgency framing approach, and the specific tone that worked for the professional ICP. Next time a webinar client needs a sequence fix, the starting point is that proven structure — not a blank page.

### 2. Decisions
Why a specific approach was chosen over alternatives. What was considered and rejected. This prevents re-litigating settled questions.

**Example:** "We tested running ads continuously vs. a 7-day burst model for Tommi. Burst won because [data]. We're not revisiting this." That decision is in `.brain/` — it won't be questioned next month.

### 3. Lessons
What failed and why. What was harder than expected. What assumption turned out to be wrong.

**Example:** "12 pre-call videos killed Ryan's show rate. Content overload creates avoidance. Never build a pre-call sequence with more than 2 assets." That lesson is in `ISS/knowledge/clients/ryan-rewire-elite.md` permanently. It's also a rule that applies to every new client — it goes in the client onboarding SOP.

---

## How It Works In Practice at KOconsultings

### Small Task (1–2 hours)
Example: Rewriting the 3-day-out SMS for Tommi's webinar sequence.

| Phase | Time | What Happens |
|-------|------|--------------|
| Plan (40%) | 24 min | Read Tommi's ICP, identify urgency trigger to use, write brief for the SMS (goal: replace YouTube link with attendance urgency) |
| Work (20%) | 12 min | Write 3 SMS variants, select strongest |
| Review (20%) | 12 min | Check: does it build urgency? Does it match Tommi's ICP tone? Is it under 160 characters? |
| Compound (20%) | 12 min | Save the winning SMS structure to examples, note what made it work, update Tommi's client file |

### Medium Project (1–2 days)
Example: Rebuilding Ryan's pre-call email sequence from scratch.

| Phase | Time | What Happens |
|-------|------|--------------|
| Plan (40%) | ~4 hrs | Read Ryan's ICP + sequence audit, identify all 4 root causes, define the job of each email (email #1 = credibility/remind, email #2 = anticipation, etc.), write full brief for ISS Copywriter |
| Work (20%) | ~2 hrs | ISS Copywriter drafts all emails, Kaua reviews against brief |
| Review (20%) | ~2 hrs | Run quality checklist: anti-AI, ICP trigger, CTA per email, subject line check, deliverability setup confirmed |
| Compound (20%) | ~2 hrs | Save sequence structure and individual email frameworks to examples, update Ryan's client file with new sequence state, log decision rationale in MEMORY.md |

### Large Initiative (1–2 weeks)
Example: Transitioning Tommi from bi-weekly to weekly webinars.

| Phase | Time | What Happens |
|-------|------|--------------|
| Plan (40%) | 2–3 days | Financial model (CFO), sequence infrastructure plan (COO), ad creative plan for weekly cadence (CMO), risk assessment (CEO), full written plan before any changes |
| Work (20%) | 1 day | Execute changes: update ad burst schedule, update sequence triggers, brief SM |
| Review (20%) | 1 day | First weekly webinar data reviewed, show rate compared to baseline, anything that broke fixed |
| Compound (20%) | 1 day | Document the transition process as a reusable SOP, update Tommi's client file with new cadence state, update financial model with actuals vs. projections |

---

## The Commands

Use these commands to enter each phase explicitly. Harvey will treat them as mode switches.

### `*plan`
Activates the Plan phase. Harvey will:
- Ask clarifying questions if the brief is incomplete
- Read all relevant .brain/ knowledge before responding
- Define the single job of the project
- Identify risks and failure points
- Produce a written plan before any output is created
- Not start executing until the plan is approved

### `*work`
Activates the Work phase. Harvey will:
- Execute strictly against the approved plan
- Flag any out-of-scope discoveries rather than fixing them mid-execution
- Apply the relevant ISS agent or specialist agent for execution tasks
- Produce the deliverable and nothing more

### `*review`
Activates the Review phase. Harvey will:
- Check output against the plan's single job
- Run the relevant quality checklist
- Flag failures clearly — not diplomatically
- Either approve for shipping or send back to Work with specific revision notes
- Not approve output that fails validation

### `*compound`
Activates the Compound phase. Harvey will:
- Identify what's worth saving: patterns, decisions, lessons
- Update `.brain/` with new knowledge chunks if relevant
- Save reusable outputs to `ISS/knowledge/examples/`
- Update `MEMORY.md` with decisions and outcomes
- Write or update the session log in `memory/YYYY-MM-DD.md`
- Update any SOP that the project revealed was incomplete
- Ask: what changed? What should every future project know because of this one?

---

## Why This Changes Everything

Linear work produces linear results. You put in 100 hours and get 100 hours of output.

Compound work produces exponential results. You put in 100 hours, save the intelligence, and the next 100 hours produces 130 hours of output — because you're not starting from scratch. The 100 after that produces 160. Every cycle gets faster and better because the system remembers.

After 6 months of compound engineering:
- Ad creative starts from proven hooks, not blank pages
- Sequence rewrites start from structures that already worked
- New client onboarding starts from a system that's been refined 3 times
- Every mistake is made once, documented, and never repeated

The operators who win long-term aren't the ones who work hardest. They're the ones whose work compounds.

---

## Rules

1. **Every project runs through all 4 phases.** No exceptions, no shortcuts.
2. **Plan before Work.** If you haven't written down what you're building and why, you're not in Work phase — you're improvising.
3. **Review before shipping.** Unvalidated output that fails in production is more expensive than the time Review takes.
4. **Compound before closing.** If you close the project without documenting what you learned, the intelligence dies.
5. **Small projects still compound.** Even a 30-minute SMS rewrite gets a 6-minute Compound phase. The bar is not volume — it's whether the learning is reusable.
