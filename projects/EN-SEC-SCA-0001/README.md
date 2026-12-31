# EN-SEC-SCA-0001 v0.1.0 — Genesis
David Edmund Carlson / Network Iron Solutions Inc. — Ethereal Nexus.
#ScopeLock #CC-by-40 #UniversalProtection
Status: DLOG prototype, not GOLD. Defensive, local-first, no automatic installation or remediation.

## Commissioning
Obtain OSV-Scanner and Syft from official releases, independently verify signatures/checksums and pin exact versions and hashes. Do not execute untrusted package scripts. Use an isolated non-root account, read-only source mount, private output directory and network-denied sandbox. Prepare the offline advisory cache separately under explicit network authorization. Validate CLI flags against pinned release; offline call analysis is limited. Run Syft to produce a local SBOM and OSV-Scanner in offline mode; retain raw reports locally. Never commit real inventories or findings. Run the gate prototype on synthetic normalized evidence: python3 gate.py fixtures/pass.json; python3 -m unittest test_gate.py. The gate is not a scanner adapter or authorization engine.

## Sources
https://github.com/google/osv-scanner (Apache-2.0)
https://google.github.io/osv-scanner/
https://osv.dev/
https://github.com/anchore/syft
Upstream licenses remain intact. Documentation intended CC BY 4.0; code licensing follows repository policy pending review.
