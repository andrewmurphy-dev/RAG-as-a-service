---
name: maybe
description: Record a design thought that might become a decision, in docs/maybe.md.
disable-model-invocation: true
argument-hint: "The thought, e.g. 'docling might beat pypdf because it keeps headings'"
---

# Maybe

Keep a log of design thoughts that are not decided yet. The log is `docs/maybe.md`. It records thinking only: it never makes a decision, and it never replaces an ADR in `docs/adr/`.

## Steps

1. Read `docs/maybe.md`. If it is missing, create it with the header in [Format](#format).
2. Find out what the arguments are:
   - **A new thought**: add an entry at the bottom.
   - **A thought already in the log**: update that entry. Add to its **Thought** line, and keep one entry per topic.
   - **A status change** (for example, "docling became ADR 0002" or "drop the tenants idea, I'm the only user"): change that entry's **Status** line only.
3. Write the entry in the user's own words, tidied for spelling. For **Why it might matter**, use the reason the user gave. If they gave none, write `not stated yet`.
4. Reply in one line: the entry's heading and its status.

Done when `docs/maybe.md` holds exactly one entry for the topic, and its **Status** matches what the user said.

## Format

The file header:

```markdown
# Maybe

Design thoughts that might become decisions. Statuses: `open`, `became ADR NNNN`, `dropped: <reason>`. Entries stay in the log after they close, so it shows how each idea turned out.
```

Each entry:

```markdown
## <topic as a short question> (YYYY-MM-DD)
**Thought:** <the thought>
**Why it might matter:** <the reason>
**Status:** open
```

The date is the day the entry was created. A status change keeps the original date.
