# Sendar Replit mock review — experimental

Published by Sendar. No Replit affiliation, approval, audited listing or actual Replit host acceptance is claimed.

This standalone repository places the exact **0.1.7** review packet at the project root for Replit GitHub import. It is a review artifact, not a production email application or a native integration. It does not replace the released Sendar skills or any partner application.

## Import and run

The official public-repository rapid-import route is:

https://replit.com/github.com/Thutos/sendar-replit-review

**Not yet host-tested.** Before opening/importing, resolve the existing owner task: confirm a no-additional-charge path and check the original partner application receipt. Prefer the existing disposable review project and frozen ZIP if importing would create an unnecessary new project. Do not grant GitHub access, accept new terms, deploy, enable Agent, buy credits or attach credentials. If Replit asks for any of these, stop. The rapid-import link has been constructed from documented syntax; its actual Replit behavior has not been verified.

Node >=20; no dependencies or API keys. Run starts `node preview.mjs` on port 3000. The page runs mocked recipes and offers a source-hashed JSON download. All CLI examples are synthetic. `npm test`, `npm run review`, and `npm run test:preview` can be run separately. No live customer test sends.

Retain project URL, dated Preview/Console evidence and the downloaded JSON. Actual Agent skill discovery is a **separate** acceptance item and requires its own authorized no-charge context. A page or JSON report is not proof of host origin, directory submission or approval.

## Frozen provenance

All 13 original packet files are unchanged from `sendar-replit-review-0.1.7.zip`, SHA256 `c36d26903e58d308209b57565edefd916f7dfdabd277288ea60a1e5d6aa31275`. `packet-files.json` lists their SHA256 values. This README and that inventory are distribution wrappers, not a new packet version. The checked-in `review-result.json` is historical **local** evidence, not a Replit report; Run regenerates it.

Historical `README.txt` and `REVIEW.md` describe the packet at build time. Their statements that it was local/unpublished are superseded only for public artifact availability by this repository; host acceptance and official submission remain unconfirmed. Do not send the historical proposed follow-up without correspondence deduplication.

## Official routes and remaining work

- Public GitHub import: https://docs.replit.com/build/import-from-providers
- Skills versus audited partner catalogue: https://docs.replit.com/features/agent/skills-directory
- Partner intake: https://replit.com/partners — existing 13 October attempt has no confirmed receipt; do not duplicate it.

Source checked 26 November 2026. Public artifact hosting is not an official Replit submission. Existing Sendar-owned technical review: https://github.com/Thutos/sendar-agent-skills/pull/1.

## Offline check of a downloaded report

This repository now includes the unchanged Sendar offline verifier **0.1.8** and exact original packet ZIP in `review-tools/`. After an authorized host run, download the JSON from Preview and check it on your own computer (Python 3 standard library only):

```sh
python3 -B review-tools/verify_report.py review-tools/sendar-replit-review-0.1.7.zip /path/to/downloaded-report.json
```

Expected archive SHA256: `c36d26903e58d308209b57565edefd916f7dfdabd277288ea60a1e5d6aa31275`.
A zero exit status means report/source integrity only. It does **not** establish where the code ran: a local or forged matching report can pass. Independently retain dated Replit Preview/Console capture and project URL; separately observe actual Agent skill discovery. No verifier result resolves the existing receipt, billing or access gates.

CI runs this same CLI against the freshly generated local report, rejects an altered report and exercises malformed/oversized/symlink archives. These are GitHub mock checks, not Replit host acceptance. The verifier is a distribution wrapper; all 13 original packet files and packet version 0.1.7 remain unchanged.

### Index independently collected evidence

After the existing no-charge/access gates are resolved and an actual run is observed, retain the downloaded report and dated capture together. The optional offline indexer records their hashes and supplied context without changing either input:

```sh
python3 -B review-tools/index_report.py downloaded-report.json dated-capture.png --project-url https://replit.com/@OWNER/PROJECT --observed-at 2026-12-03T09:00:00+02:00 --output evidence-index.json
```

The indexer pins the original archive, checks report integrity, requires a project URL and timezone-aware timestamp, rejects empty captures and refuses to overwrite an existing output. It does not inspect or authenticate capture contents. **All context is user-supplied; a local report and synthetic capture can pass.** Independently review provenance and retain the original files. Host execution remains unproven, Agent discovery unverified, and receipt/approval/listing unset. This Sendar-authored distribution helper is not part of the frozen 0.1.7 packet and makes no Replit affiliation claim.

### Recheck a retained evidence bundle

The Sendar-authored checker **0.1.1** revalidates the downloaded report against the pinned packet and compares the retained report/capture bytes and all index fields:

```sh
python3 -B review-tools/check_index.py evidence-index.json downloaded-report.json dated-capture.png
```

It rejects replaced or reformatted inputs, unsupported fields and modified approval/host claims. It performs no network access and does not modify evidence. A passing result proves only internal consistency, not authentic host origin: replacing all inputs and recomputing an index remains possible. Preserve independently collected originals; this is not a signature, receipt or Replit acceptance. Original packet 0.1.7 and verifier 0.1.8 remain unchanged.

Checker 0.1.1 and the indexer reject duplicate JSON object keys at every depth and non-JSON numeric constants (NaN/Infinity). This prevents last-key-wins parsing from hiding conflicting evidence claims. Valid existing index 0.1.0 files remain supported. The standalone verifier 0.1.8 is unchanged; use the indexer/checker for this additional retained-bundle check. No host provenance or approval is established.

### Project-context validation (12 December 2026)

The distribution indexer/checker 0.1.2 rejects empty owners, dot path segments, percent-encoded aliases, whitespace and control characters in the supplied project URL. Use the canonical `https://replit.com/@owner/project` form (ASCII letters, digits, underscores or hyphens for owner; unreserved ASCII characters for project). This intentionally narrow input format is not a claim about every URL Replit supports. Existing canonical indexes remain compatible. URL validation does not authenticate the project or its execution. Frozen packet 0.1.7, index format 0.1.0 and standalone verifier 0.1.8 are unchanged.

### Downloadable CI baseline (24 December 2026)

Successful matrix jobs now retain a 14-day `github-mock-only-node-*` artifact containing the freshly generated report, frozen-file inventory, Node version and SHA-256 index. `scope.json` records the exact GitHub commit and run URL and explicitly leaves Replit host execution, Agent discovery, official submission, approval and listing unproven. Download from the corresponding GitHub Actions run to compare the local/GitHub baseline with independently collected host evidence; never present this artifact as a Replit capture. No original packet files or versions changed.
