# All 55 projects

| # | Repo | Category | Problem | Executive value |
|---|---|---|---|---|
| 01 | `necropolis` | Discovery & Inventory | Nobody can say which resources are alive, dying, or dead. | One defensible number for what the estate actually contains and what is dead weight. |
| 02 | `ghost-census` | Discovery & Inventory | Resources exist in the cloud but in no IaC state file. | Closes the gap between what is approved and what is running. |
| 03 | `orphanage` | Discovery & Inventory | Creator, pipeline, or employee is gone; nobody owns the resource. | Removes unowned risk surface after reorgs and attrition. |
| 04 | `shadow-ledger` | Discovery & Inventory | Spend appears on the bill with no CMDB record or owner. | Finance can attribute 100% of spend; unexplained spend becomes an exception list. |
| 05 | `tomb-raider` | Discovery & Inventory | Forgotten regions and opt-in zones are unmonitored. | Eliminates blind spots auditors and attackers both look for. |
| 06 | `dns-archaeologist` | Discovery & Inventory | Dangling DNS records point at things that no longer exist. | Cuts reputational and takeover exposure on public domains. |
| 07 | `snapshot-sprawl` | Discovery & Inventory | Orphaned snapshots and images outlive their source systems. | Direct storage cost reduction with lineage-backed proof of safety. |
| 08 | `bucket-bones` | Discovery & Inventory | Cold object stores nobody has opened in years. | Archive or delete with retention-class evidence. |
| 09 | `owner-heartbeat` | Ownership & Policy | Ownership tags go stale; attestation never repeats. | Quarterly attestation with automatic escalation to the accountable executive. |
| 10 | `ttl-enforcer` | Ownership & Policy | Temporary dev resources never expire. | Policy-as-code that makes 'temporary' actually temporary. |
| 11 | `sunset-tags` | Ownership & Policy | Resources launch with no owner or end date. | Untagged resources get a countdown instead of a free pass. |
| 12 | `offboard-sweep` | Ownership & Policy | Leavers' resources survive their employment. | HR event triggers asset reassignment or retirement within SLA. |
| 13 | `team-dissolver` | Ownership & Policy | Teams are reorganised away; their estate stays. | Reorgs stop leaving stranded assets. |
| 14 | `project-reaper` | Ownership & Policy | Closed projects keep paying rent. | Project closure formally triggers asset teardown. |
| 15 | `sandbox-janitor` | Ownership & Policy | Sandboxes accumulate and leak cost and data. | Hard budget ceiling on experimentation. |
| 16 | `lease-manager` | Ownership & Policy | Leases lapse without renewal and nobody notices. | Renew-or-retire discipline for every non-permanent asset. |
| 17 | `scream-test` | Safe Decommission Workflow | Teams fear deleting things that might still matter. | Structured quarantine converts fear into evidence. |
| 18 | `four-eyes` | Safe Decommission Workflow | A single engineer can delete production assets. | Enforced dual approval on every irreversible production action. |
| 19 | `blast-radius` | Safe Decommission Workflow | Unknown dependencies make decommissioning dangerous. | Heavily-referenced idle assets surface for architectural review, not deletion. |
| 20 | `dependency-unwinder` | Safe Decommission Workflow | Idle assets still have inbound references. | Produces the unwinding order that avoids outages. |
| 21 | `reversible-delete` | Safe Decommission Workflow | Deletes are permanent and mistakes are expensive. | Every delete is staged and recoverable until final approval. |
| 22 | `quarantine-lane` | Safe Decommission Workflow | Public-facing idle assets are an open door. | Instantly neutralises exposed idle assets without destroying them. |
| 23 | `change-ticket-bot` | Safe Decommission Workflow | Decommissions bypass change management. | Every action carries a change record automatically. |
| 24 | `rollback-vault` | Safe Decommission Workflow | No verified backup exists before deletion is proposed. | No backup, no delete: enforced, not requested. |
| 25 | `retention-clock` | Retention & Compliance | Data is kept past its retention period. | Reduces breach and discovery liability. |
| 26 | `legal-hold-guard` | Retention & Compliance | Automation could destroy data under legal hold. | Provable assurance that litigation holds always win. |
| 27 | `crypto-shred` | Retention & Compliance | Restricted data persists in backups and replicas. | Key destruction as defensible deletion at scale. |
| 28 | `media-sanitizer` | Retention & Compliance | Retired disks leave without verified sanitisation. | Chain-of-custody evidence for every retired device. |
| 29 | `disposal-certificate` | Retention & Compliance | Regulators ask for proof of disposal and there is none. | Auditor-ready certificate generated for every disposal. |
| 30 | `privacy-eraser` | Retention & Compliance | Personal data outlives its lawful purpose. | Operationalises erasure duties under GDPR, NDPA and similar laws. |
| 31 | `sox-evidence-pack` | Retention & Compliance | Auditors request decommission evidence manually each cycle. | Evidence assembled continuously instead of in audit-season panic. |
| 32 | `audit-ledger` | Retention & Compliance | Out-of-band production changes leave no trace. | Tamper-evident ledger of every lifecycle event. |
| 33 | `zombie-compute` | FinOps | Idle VMs run for years. | Largest, fastest cloud savings with low risk. |
| 34 | `idle-db` | FinOps | Databases with zero connections still bill 24/7. | Direct savings on the most expensive idle assets. |
| 35 | `volume-orphan` | FinOps | Unattached volumes survive instance termination. | Recurring waste eliminated. |
| 36 | `ip-hoarder` | FinOps | Unattached public IPs cost money and scarce address space. | Small per-unit cost, large fleet-wide total. |
| 37 | `lb-ghost` | FinOps | Load balancers with zero traffic stay provisioned. | Removes pure fixed-cost waste. |
| 38 | `license-reclaim` | FinOps | Paid SaaS seats are unused. | Seat reclamation ahead of renewal negotiations. |
| 39 | `commitment-orphan` | FinOps | Reserved capacity is under-used after migrations. | Right-sizes multi-year commitments before they compound. |
| 40 | `nat-waste` | FinOps | NAT gateways with no traffic keep billing. | Hidden network fixed cost removed. |
| 41 | `dangling-takeover` | Security Exposure | DNS targets are gone and can be claimed by attackers. | Prevents brand-damaging subdomain takeover. |
| 42 | `key-graveyard` | Security Exposure | Old access keys remain valid forever. | Eliminates a top credential-theft path. |
| 43 | `stale-cert` | Security Exposure | Expired certificates linger in stores and configs. | Prevents outages and trust-store clutter. |
| 44 | `role-reaper` | Security Exposure | Unused privileged roles accumulate. | Shrinks standing privilege, a core zero-trust goal. |
| 45 | `service-account-sunset` | Security Exposure | Service accounts outlive their owners. | Non-human identities get lifecycle governance. |
| 46 | `open-port-orphan` | Security Exposure | Public security groups attach to nothing. | Removes misleading, dangerous firewall rules. |
| 47 | `secret-expirer` | Security Exposure | Secrets are never rotated or retired. | Rotation compliance with a built-in kill switch. |
| 48 | `namespace-sweeper` | Platform, SaaS & Enterprise | Stale Kubernetes namespaces pile up. | Cluster capacity and noise reduced. |
| 49 | `helm-ghost` | Platform, SaaS & Enterprise | Helm releases run outside GitOps. | Single source of truth for deployments. |
| 50 | `image-prune` | Platform, SaaS & Enterprise | Registries hold images no deployment references. | Storage and supply-chain surface reduced. |
| 51 | `ci-runner-retire` | Platform, SaaS & Enterprise | Self-hosted CI runners idle indefinitely. | Fewer long-lived, privileged build hosts. |
| 52 | `saas-app-sunset` | Platform, SaaS & Enterprise | SaaS apps nobody uses hold company data. | Shadow-IT retirement with data export first. |
| 53 | `batch-job-retire` | Platform, SaaS & Enterprise | Legacy mainframe and batch jobs run for a year with no consumer. | Safe path to retire legacy cost in banks and agencies. |
| 54 | `vendor-offboarding` | Platform, SaaS & Enterprise | Vendor access persists after contract end. | Third-party risk closed at contract expiry. |
| 55 | `program-closeout` | Platform, SaaS & Enterprise | Government programmes end; assets and data do not. | Programme closure triggers formal asset and records disposition. |
