---
id: D-007
title: Measure cost-to-resolution time from the client's data instead of assuming a lag
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-03
revisit_when: The client supplies the sample data
access: internal
---
## Decision
The brief asks the client for dated samples across four stages: expense to reporting, reporting to detection, detection to resolution. No lag figure is claimed beforehand.

## Why
A 30 to 60 day lag was an assumption, and no trusted published average supports it. The closest figures are an 8-day average month-end close for construction firms (Sage Intacct survey, 2020), which covers only part of the path, and about 14 hours a week of non-productive time (Autodesk and FMI, 2018). Both are vendor-sourced. The client's own timings are the only credible evidence, and Bill wanted the measure to run from the expense through reporting, finding the error, and resolution.

## Options considered
- Quote an industry average: rejected, none found.
- Use the 8-day close as a baseline: rejected, because it measures only one slice.

## Consequences
The case for the brain rests on the client's measurements. A sample of 30 to 50 recent costs plus known discrepancies is requested.

## Evidence
Web research 2026-12-03; see `leadership-decision-brief.md`.
