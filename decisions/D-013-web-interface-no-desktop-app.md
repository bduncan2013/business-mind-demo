---
id: D-013
title: Owner and SME interfaces are web-based; no desktop app
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-04
revisit_when: Owners need local file access (for example inspecting the Excel workbooks), or the pilot shows review latency is caused by the interface
access: internal
---
## Decision
Owners and SMEs use a web interface behind the client's single sign-on. No desktop application is built.

## Why
A desktop app mostly adds a persistent presence and native notifications, which the client's existing channels can supply. It would add packaging, approval and updating work for the client's IT on more than one operating system, tokens stored on laptops that can be lost, and another product for the consultant to maintain. The four-lens review already flagged a bespoke app as a maintenance and lock-in risk. Engagement is driven more by meeting owners where they work than by a new icon.

## Options considered
- Desktop app on Mac and Windows: rejected.
- Web interface installable as an app-like window where the client allows it: acceptable, no extra build.
- Notifications through the client's email or chat tools with a link to the web interface: preferred.

## Consequences
Review actions must still be the owner's own authenticated action on the git platform (see D-004), so the web form acts through the owner's sign-in, not an app account. The owner experience should be one-click approve or reject with a short evidence note.

## Evidence
Discussion 2026-12-04.
