# Decisions

The log of decisions about how this system is built and run, and **why**. Not part of the brain's answerable tiers: agents answering business questions do not read this folder. Business definitions and facts belong in `definitions/` and `facts/`.

- One file per decision: `D-NNN-short-name.md`. Copy `_TEMPLATE.md`.
- The **Why** and **Options considered** sections are the point. A decision without its reason is just a rule nobody can safely change.
- Never edit a decided record to change history. Write a new record and set the old one to `superseded` with `superseded_by`.
- Security-sensitive detail (credentials, token stores, network layout) stays out of this folder. Link to the client's own restricted records instead.
- `schema/validate.py` checks the required fields and that a Why exists.

| Status | Meaning |
|---|---|
| decided | A named person decided it |
| proposed | Recommended, not yet decided; says who must decide |
| superseded | Replaced; points to the new record |
