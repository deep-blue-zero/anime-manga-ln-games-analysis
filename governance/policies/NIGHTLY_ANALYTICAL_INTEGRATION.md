# Analytical integration

Pull requests reach `main` through one deterministic merge gate, `tools/nightly_integration.py`. Two callers use it:

- the **CI and PR Integration Steward** (the CI agent), a scheduled cloud agent of any provider, for open owner PRs;
- the owner, through the manual **Bulk merge analysis branches** workflow (`.github/workflows/nightly-integration.yml`), for every `series/<stable-slug>` and `studies/<stable-slug>` branch at once.

The gate enforces the mechanics below in code. This document states what the CI agent is for and what remains the owner's decision.

## CI and PR Integration Steward

The owner delegates routine integration to the CI agent. Each scheduled run it:

1. reviews every open, owner-authored, same-repository PR against `main`: the complete diff, its audit result and any CI failure evidence, including any routing `catalog_note` that records progress instead of describing the project;
2. reconciles a PR that is behind `main` by merging `main` into its branch, and fixes regressions in analysis, character data or code with ordinary commits on that branch. A broken character reference that needs curation judgment gets the `character-repair` label and a comment naming the record, and the discovery agent repairs it;
3. merges only by running the gate from a fresh checkout of current `main`, once per reviewed PR with `--branch` and `--expect-head`, so a commit pushed after the review waits for the next one;
4. follows `main`'s own full audit of its last merge (the receipt's `integration_sha`) to a result, because the gate does not wait for it. The merge does not count as verified on `main` until that audit passes, and a housekeeping run is not a substitute. If the run has to end first, the next run starts there. It reports any failed audit of `main` and opens a repair PR for the owner to merge.

Candidates come from `series/`, `studies/` and `agent/` branches (including the continuing `agent/tooling` and `agent/governance`), the `codex/`, `chatgpt/` and `claude/` branches tools create, and the `character-registry` and `character-reconstruction` branches. The CI agent puts a repair that is not on a PR's own branch on the matching maintenance branch. If that branch already has an open PR, the repair joins it only when it shares that PR's purpose; otherwise it goes on a temporary `agent/<purpose>` branch.

Pushed analysis is never left without a PR. Each run, the CI agent opens one for any `series/` or `studies/` branch that has no open PR but carries content in its own root that never reached `main`. Commits alone don't count: squash-merged history makes many branches look ahead while their content is already on `main`. An author who isn't ready to publish opens a draft PR instead, which is a hold. A branch name grants nothing: the gate checks each PR's paths. Character discovery and reconstruction PRs are ordinary candidates. The repository audit confines `character-registry` to its two files. The gate accepts reconstruction outputs only from `character-reconstruction`, which may change nothing else. Until the owner accepts reconstruction calibration (`publication_phase: ROUTINE`), the gate leaves every reconstruction PR for the owner.

### What waits for the owner

The gate refuses any PR that touches a guardrail path:

- `.github/`, the gate itself, this document and `AGENTS.md`;
- owner authorization records: `governance/repository-controls/` (publication grants, sealed-reading releases, the reconstruction phase gate, identities and tracked-file limits), and the archived migration records in `governance/archive/`;
- `crosswalk/`, `provenance/`, `LICENSE.md` and `THIRD_PARTY_NOTICES.md`;
- what GitHub Pages publishes: `PAGES_PUBLICATION.md` and `tools/stage_pages_site.py` (the allowlist and workflow are covered above);
- in `studies/pactrih-ethical-topology/`, anything that carries or defines an ethical score: `data/`, `interactive/`, `methodology/`, `scripts/`, `audits/release_manifest.json`, `maintenance/assessments/`, `maintenance/baseline_profiles.jsonl` and `maintenance/calibration/anchor_bank.json`; and `tools/pactrih_scale.py`, which lists the permitted scores. Eligibility screenings, calibration exercises and the checkpoint carry no accepted score and integrate normally.

The owner merges those personally, and that merge is what makes an authorization record count.

The CI agent also leaves a PR for the owner, by adding the `nightly-hold` label with a short comment, when it:

- removes or loosens a validation check, test or control value, or would need to in order to pass;
- changes source admission, rights or provenance boundaries;
- makes an interpretive or substantively ambiguous change that the evidence does not settle;
- is a substantive reconstruction PR (a new candidate, supersession or promotion) after calibration is accepted. Only the owner merges a promotion.

Never weaken a check or manufacture a green result. A failing PR is repaired or held, never merged.

### Holds

Draft status and the `nightly-hold` label are the only hold signals. A hold seen at any point in a run blocks that PR for the rest of the run. Only the owner releases a hold. The CI agent may add one but never removes one.

## Merge gate

For each candidate the gate:

- confirms the branch's owner-authored PR, approved commit identities and allowed paths (an analysis branch may change only its own root, the five housekeeping routing outputs and a separately identifiable curation repair that touches only discovery outputs);
- waits for the trusted `Repository integration audit` to report success on the exact head (for an analysis branch whose routing outputs were stale, that is housekeeping's child commit);
- merges `main` into a stale branch only when Git merges cleanly, and otherwise leaves the conflict for the CI agent or author;
- merges through GitHub's protected PR endpoint with the exact audited head as a merge commit;
- checks that the merge commit's tree equals the audited head.

Before any write, an apply run confirms that the gate's bytes match current `main`, the token belongs to the owner, the `main` ruleset still blocks deletion and force-pushes and requires the strict audit, and `main` passes the check below. It repeats the ruleset and `main` checks immediately before each merge.

A bulk-merge run also confirms that the repository has no other collaborator, pending invitation or write-enabled deploy key. The CI agent's runs skip that check, because the GitHub proxy in its cloud environment refuses those reads. Instead, the owner confirms owner-only access whenever changing repository settings.

If `main` moves during a run, the remaining candidates wait for the next run. If a merge's tree is not the audited one, the receipt says `integrated_unverified` and the run stops. Never revert, force-push or rewrite `main`.

### `main`'s own audit

Every merge starts a full audit of `main`. The merge has exactly the tree that passed on the PR head, so the gate merges the next PR while that audit runs. Its receipt says `merged_audit_pending`: the tree is confirmed, the full audit is not. The gate refuses to merge while the newest finished audit of `main` is a failure, including one that ended without reporting a status, so the owner merges the repair. It waits when more than five merges in a row are unaudited, when a commit on `main` has no audit run, or when it did not come from an audited, up-to-date PR head.

A PR that changes only analytical content leaves six slow tests to `main`'s audit (see `REPOSITORY_CONTROLS.md`). A failure can therefore surface on `main` first, with up to five later merges on top of it.

## Running the CI agent

- Use one fine-grained owner token for this repository with Contents and Pull requests read/write, and Actions and Commit statuses read. Supply it as `OWNER_TOKEN`. Do not place it in files, PR text, logs or chat. The `NIGHTLY_INTEGRATION_TOKEN` secret needs the same permissions plus Administration read, for the access check.
- Run `python tools/nightly_integration.py --mode apply --branch <branch> --expect-head <reviewed SHA> --report <path>` from a fresh checkout of `main`, and keep the printed JSON receipt in the run's report. Apply over open PRs refuses to start without both options. `--mode preview` makes no writes.
- Run one instance at a time per host. Concurrent writers are safe but waste effort, because GitHub's exact-head merge and strict up-to-date rule let only one succeed.

## Bulk merge workflow

The owner dispatches **Bulk merge analysis branches** on `main` with `preview` or `apply` and an optional single branch. It runs the same gate with `--candidates analysis-branches`, using the `NIGHTLY_INTEGRATION_TOKEN` secret. It opens a PR for an analysis branch that has none. The workflow token stays read-only, and the workflow runs only by manual owner dispatch.

The Actions step summary and run log hold each run's JSON receipt.
