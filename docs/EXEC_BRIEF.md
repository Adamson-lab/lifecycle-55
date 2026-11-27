# Executive brief: resource lifecycle & decommissioning

**The cost nobody budgets for:** every resource ever created keeps costing money, expanding attack surface and creating audit exposure until someone safely retires it. Most organisations create faster than they retire, because retirement feels risky.

**The approach:** make retirement boring and provable.

| Principle | How it shows up |
|---|---|
| Detect with evidence | 55 rule packs, each a short readable policy |
| Never surprise anyone | Owner notice and grace period before any action |
| Reversible before irreversible | Quarantine, then verified snapshot, then delete |
| Humans on dangerous steps | Dual approval for production or regulated data |
| Law beats automation | Legal hold always blocks |
| Prove it later | Hash-chained audit log and disposal certificate |

**Who benefits**
- **CFO / FinOps:** idle spend, orphaned commitments, unused licences (projects 33-40, 4, 7)
- **CISO:** dangling DNS, stale keys and roles, orphaned public rules (41-47)
- **CRO / Compliance / Internal Audit:** retention, sanitisation, disposal evidence (25-32)
- **COO / CIO:** ownership, reorg and leaver hygiene, legacy retirement (9-16, 53)
- **Public sector:** programme closeout, records disposition, vendor offboarding (54-55)

**Rollout (90 days):** 0-30 inventory only (projects 1-8, report mode). 31-60 notify-only on low-risk sets (sandbox, volumes, IPs). 61-90 enable quarantine with approvals, then deletion for non-production.

**Caveat:** thresholds, retention periods and regulatory duties (SOX, GLBA, NIST 800-53/800-88, GDPR, Nigeria's NDPA and sector rules) must be set by your Legal and Compliance teams. This repo gives the mechanism, not legal advice.
