---
id: proposed.procore.netsuite_integration
tier: 4
claim_type: system
stated_by: Jackie (Procore Administrator; role-played by Bill)
stated_on: 2026-12-01
interview_id: int-006
status: proposed
access: internal
---
**Claim (testimony):** An integration connects Procore and NetSuite.
- **Procore → NetSuite:** customers, vendors, commitments, commitment change orders, commitment invoices; project number at creation.
- **NetSuite → Procore:** prime contracts, prime change orders, direct costs.
- Cost codes are consolidated to GL accounts through a cross-reference table ([[proposed.procore.cost_code_gl_crossref]]).

**Unknown:** frequency, maintainer of the integration itself, failure handling, which statuses sync (e.g. only fully approved commitments?).
**Conflicts with:** [[proposed.prime_contract.source_of_truth]] on where prime contracts originate.
**Not verified.**
