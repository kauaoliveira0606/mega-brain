# The Digestive System — Turn Any Content Into Knowledge

Paste the prompt below into Claude Code along with any content (transcript, article, course notes, PDF text) to automatically break it down into knowledge chunks for your brain.

---

## The Prompt

```
I'm going to give you content to digest into my knowledge base. Process it following these rules:

1. IDENTIFY the key concepts, frameworks, strategies, and actionable knowledge in this content.

2. CHUNK each concept into its own file:
   - Max ~4KB per file (roughly 500-800 words)
   - One concept per file
   - If a concept is too big, split it into logical sub-chunks

3. FORMAT each chunk as markdown:
   - Title: clear, descriptive
   - Summary: 1-2 sentence overview
   - Body: the actual knowledge, structured with headers and bullets
   - Cross-references: link to related chunks if they exist
   - Source: where this knowledge came from

4. NAME each file using this ID system:
   - Format: DOMAIN-CAT-NUM.md
   - Domains: MKT (marketing), SAL (sales), OPS (operations), CPY (copywriting), ADS (advertising), FNL (funnels), CTN (content), BIZ (business strategy)
   - Category: 3-letter abbreviation (STR=strategy, TAC=tactics, FRM=framework, TMP=template, CST=case study)
   - Number: 3 digits, sequential (001, 002, etc.)
   - Example: MKT-FRM-001.md = Marketing Framework #001

5. SAVE files to the appropriate location:
   - Create domain folders in knowledge/ if they don't exist
   - knowledge/marketing/, knowledge/sales/, knowledge/copywriting/, etc.

6. UPDATE knowledge/_INDEX.md:
   - Add each new chunk to the index table
   - Include ID, filename, and brief description

7. REPORT what you created:
   - List all chunks created with IDs
   - Note any concepts that need more context from me
   - Suggest related topics I should add next

Here's the content to digest:

[PASTE YOUR CONTENT HERE]
```

---

## Tips
- **Longer content = more chunks.** A 1-hour course transcript might produce 10-20 chunks.
- **Run it multiple times.** Feed in different content: podcasts, courses, articles, your own notes.
- **Quality check:** After digesting, ask Claude to read back a chunk and explain it. If the explanation is weak, the chunk needs more detail.
- **Compound it:** After every major project, digest what you learned: "Here's what we did for [client]. Digest the strategy, what worked, and what we'd do differently."
