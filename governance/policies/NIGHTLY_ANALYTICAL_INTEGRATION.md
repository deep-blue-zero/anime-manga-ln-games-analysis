# Analytical integration

Pull requests reach `main` through one deterministic merge gate, `tools/nightly_integration.py`. Two callers use it:

- the **CI and PR Integration Steward** (the CI agent), a scheduled cloud agent of any provider, for open owner PRs;
- the owner, through the manual **Bulk merge analysis branches** workflow (`.github/workflows/nightly-integration.yml`), for every `series/<stable-slug>` and `studies/<stable-slug>` branch at once.

The gate enforces the mechanics below in code. This document states what the CI agent is for and what remains the owner's decision.

## CI and PR Integration Steward

The owner delegates routine integration to the CI agent. Each scheduled run it:

1. reviews every open, owner-authored, same-repository PR against `main`: the complete diff, its audit result and any CI failure evidence, including any routing `catalog_note` that records progress instead of describing the project;
2. reconciles a PR that is behind `main` by merging `main` into its branch, and fixes regressions in analysis, character data or code with ordinary commits on that branch. A broken character reference that needs curation judgment gets the `character-repair` label and a comment naming the record, and the discovery agent repairs it;
3. merges only by running the gate from a fresh checkout of current `main`, once per reviewed PR with `--branch` and `--expect-head`, so a commit pushed after the review waits for the next one.

Candidates come from `series/`, `studies/` and `agent/` branches (including the continuing `agent/tooling` and `agent/governance`), the `codex/`, `chatgpt/` and `claude/` branches tools create, and the `character-registry` and `character-reconstruction` branches. The CI agent puts a repair that is not on a PR's own branch on the matching maintenance branch. If that branch already has an open PR, the repair joins it only when it shares that PR's purpose; otherwise it goes on a temporary `agent/<purpose>` branch.

Pushed analysis is never left without a PR. Each run, the CI agent opens one for any `series/` or `studies/` branch that has no open PR but carries content in its own root that never reached `main`. Commits alone don't count: squash-merged history makes many branches look ahead while their content is already on `main`. An author who isn't ready to publish opens a draft PR instead, which is a hold. A branch name grants nothing: the gate checks each PR's paths. Character discovery and reconstruction PRs are ordinary candidates. The repository audit confines `character-registry` to its two files. The gate accepts reconstruction outputs only from `character-reconstruction`, which may change nothing else. Until the owner accepts reconstruction calibration (`publication_phase: ROUTINE`), the gate leaves every reconstruction PR for the owner.

### What waits for the owner

The gate refuses any PR that touches a guardrail path:

- `.github/`, the gate itself (including `tools/integration_train.py`, `tools/train_author.py`, `tools/train_gate.py` and `tools/train_audit.py`), this document and `AGENTS.md`;
- owner authorization records: `governance/repository-controls/` (publication grants, sealed-reading releases, the reconstruction phase gate, identities and tracked-file limits), and the archived migration records in `governance/archive/`;
- `crosswalk/`, `provenance/`, `LICENSE.md` and `THIRD_PARTY_NOTICES.md`;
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
- checks that the merge commit's tree equals the audited head and waits for `main`'s own audit of it.

Before any write, an apply run confirms that the gate's bytes match current `main`, the token belongs to the owner, the `main` ruleset still blocks deletion and force-pushes and requires the strict audit, and `main`'s latest audit passed. It rechecks the ruleset immediately before each merge.

A bulk-merge run also confirms that the repository has no other collaborator, pending invitation or write-enabled deploy key. The CI agent's runs skip that check, because the GitHub proxy in its cloud environment refuses those reads. Instead, the owner confirms owner-only access whenever changing repository settings.

If `main` moves during a run, the remaining candidates wait for the next run. If `main`'s audit of a merge fails or does not finish, the change is integrated but unverified: the run stops, and every later run refuses to start until `main` is green again. Repair forward. Never revert, force-push or rewrite `main`.

## Running the CI agent

- Use one fine-grained owner token for this repository with Contents and Pull requests read/write, and Actions and Commit statuses read. Supply it as `OWNER_TOKEN`. Do not place it in files, PR text, logs or chat. The `NIGHTLY_INTEGRATION_TOKEN` secret needs the same permissions plus Administration read, for the access check.
- Run `python tools/nightly_integration.py --mode apply --branch <branch> --expect-head <reviewed SHA> --report <path>` from a fresh checkout of `main`, and keep the printed JSON receipt in the run's report. Apply over open PRs refuses to start without both options. `--mode preview` makes no writes.
- Run one instance at a time per host. Concurrent writers are safe but waste effort, because GitHub's exact-head merge and strict up-to-date rule let only one succeed.

## Bulk merge workflow

The owner dispatches **Bulk merge analysis branches** on `main` with `preview` or `apply` and an optional single branch. It runs the same gate with `--candidates analysis-branches`. Only serial apply receives the `NIGHTLY_INTEGRATION_TOKEN` secret and can open a PR for an analysis branch that has none. The workflow token stays read-only, and the workflow runs only by manual owner dispatch.

The serial Actions step summary and run log hold each run's JSON receipt. The separate `train-preview` option forecasts open PRs with the read token only. It ignores the single-branch filter, accepts no review material and prints JSON to the log.

## Analytical train (preview only)

Serial integration above remains the only production route. The [train control](../repository-controls/integration-train.json) binds the three workflows by SHA-256. Changing a workflow requires reviewing and updating its binding in the same owner-controlled change. There is no aggregate apply switch, remote staging push, PR creation, label change or branch cleanup. The serial gate rejects the reserved `integration-train/` namespace. No push trigger has been added for it.

### Operator procedure

Use a fresh full checkout of accepted `main`, the hash-locked validation dependencies, Git with `merge-tree --write-tree` and a new report path outside the checkout. Keep reports and failure logs in trusted storage. Do not import PR-supplied receipts or run this controller from the branch being reviewed.

```sh
python tools/nightly_integration.py --mode preview --train --batch-size 3 --report ../forecast.json
python tools/train_author.py --branch series/example --base <full-main-sha> --head <full-source-sha>
python tools/nightly_integration.py --train --reviews ../reviews.json --audit-train --report ../prospective.json
```

1. The forecast is read-only on GitHub. It needs the same reads as serial preview. It records the pinned base, the latest audit, the proposed order, predicted size, held and excluded heads, constraints and conflicts. The `tier_a` field records whether the mechanical author scan found reviewable material. Read `source_audit` separately. A failed or unverifiable push excludes the PR even if that scan passed. A successful inventory may have zero eligible members. `forecast` assumes reviews could arrive. Only `order` identifies selected receipts. `insufficient_reviewed_members` never produces an aggregate.
2. Fetch the exact objects locally for the second command. It runs the author scan and focused routing and evaluation regressions from pinned main. Inspect every commit and the complete diff at the reported unique merge base. Review evidence, authority, editorial quality, admission, supersession, holds, repairs and latent dependencies under the normal steward rules. The review must cover the full history that will become reachable. Neither a label nor a check result provides this judgment.
3. For a local rehearsal, supply one external JSON array of review objects. Each object's `subject` is the exact `review_subject` from the forecast, including repository, PR, branch, merge base, head, tree, authored patch digest and digests of the author and source receipts. Preserve all fields. The signed object also contains `schema` equal to `analytical-train-review/v1`, `reviewer` equal to `deep-blue-zero`, `role` equal to `integration-steward`, `reviewed_at` with a UTC offset, and each explicit finding in `REQUIRED_FINDINGS` in `tools/train_gate.py`. Sign only after independently making those findings. Unresolved dependencies, owner decisions and changed source, rights or provenance boundaries are ineligible.
4. The rehearsal verifier uses a separate owner-provisioned review key in `TRAIN_REVIEW_KEY` (at least 32 random bytes, hex encoded). Append `mac`, the lowercase HMAC-SHA256 of the other fields in compact, key-sorted UTF-8 JSON without ASCII escaping. The verifier rejects duplicate PRs, malformed or altered receipts, future times and reviews over 24 hours old. Never place a key in Git, workflow inputs, a report or PR text. A shared rehearsal secret permits any holder to sign. It cannot establish independent human approval. The production custody and revocation mechanism requires separate owner acceptance.
5. Omit `--audit-train` to inspect only a constructed tree. With that flag, the controller runs a complete local audit of the exact staging commit and rechecks live observations. The local result cannot publish or satisfy a GitHub status. Re-run from fresh inputs after interruption. Reusing an old report as authorization is prohibited.

For a demonstration without credentials or live PRs, run `python tools/tests/replay_train.py --output ../demo`. Add `--full` from a clean committed implementation to run real prospective and post-integration audits in the disposable repository. The small fixture simulates both audits. Both variants simulate provider metadata, owner acceptance and branch protection. `preview.json`, `manifest.json` and `result.json` show the unsigned forecast, constructed train and local verification respectively. No output is a publication grant.

Use a fresh local output directory. The rehearsal reserves one writer with an exclusively created file named `integration-writer`. A partial or unreadable marker, including a directory left by an earlier rehearsal, blocks acquisition. After successful main verification, `verified_pending_release` records that the writer still needs reconciliation. Only a confirmed release permits `rehearsal_verified`. Treat `release_unconfirmed` or an interrupted release as a stop. Preserve the receipt and any marker, inspect the actual refs and store, and never replay the merge. Cloud-synchronized local folders cannot coordinate writers on different machines.

Add `--compare` to exercise both controllers over the same three clean analytical edits. One history starts current, the other starts one unrelated change behind. The fixture keeps all writes inside the local graph and checks final tree equality and reviewed ancestry. `comparison.json` counts simulated audit events after the starting base audit, including each initial author push. Timings measure local orchestration only. Measure provider latency, actual audit cost and human review separately before changing capacity assumptions.

### Selection and construction

Select two to five reviewed PRs, three by default, ordered by original creation time and PR number. Deferred members retain their age. Only one open PR per same-repository owner branch is allowed. The pilot accepts regular analytical text additions and edits within one registered series or study, with a verified entrypoint. Descriptor edits may change only `catalog_note`. Route deletions, new roots, semantic routing changes, code, ambiguous histories, changes in the same project on main, discovery repairs, all reconstruction changes and the entire PACTRIH study elsewhere. The ordinary owner and hold rules apply throughout. An explicit dependency, overlapping unpublished history, shared affected subject or cross-member reference precludes independent admission. Automated checks cannot establish interpretive independence.

The author scan separates the merge-base delta from inherited state. It verifies commit identities, intermediate paths and blobs (even reverted changes), and accepts only reproducible two-parent imports of existing main history. A generated-only child must have the approved housekeeping identities, exact parent marker and generator bytes. A pending status is usable only for source review when the trusted completed push and an independently recomputed routing deferral agree. A generated dispatch must additionally identify the exact child in the trusted run title and have its trusted pending parent. Older or ambiguous dispatches remain on the serial path. An actual failure is never converted to a deferral.

In a disposable bare graph, start at pinned main and preserve each reviewed head as the second parent of an ordinary merge commit. No member is synchronized or rewritten. Only the five [routing outputs](AUTOMATED_GLOBAL_INDEX_MAINTENANCE.md) can conflict mechanically. Preserve main's wrapper text and existing registry rows, apply the verified descriptors with the existing synchronizer and render the combined catalogs once. Intermediate unpublished commits carry the base projection. Check every intermediate and final diff by exact path, old and new blob, mode and change type against the accumulated reviewed union. Verify the five output bytes separately. The final staging ref is `integration-train/<admission-digest>` in the disposable graph.

The manifest binds the main SHA and control objects, ordered PRs, signed reviews, source runs, complete member deltas, conflicts, intermediate parents, combined head and tree, output hashes, observations and timings. Rebuild and compare the entire combination before relying on it. Each new main base requires a fresh plan and signed receipts. A changed source, merge base, validation receipt or author digest also requires fresh review. A failed combination grants no subset permission.

### Check placement

| Control | A, author and member | B, exact prospective tree | C, exact main merge |
|---|---|---|---|
| Review, author and committer identities, PR owner, holds, branch and repair scope | Per member, including reachable side history | Replay each member, check union and identities, re-read PRs | Verify both parents and each pinned head in history |
| Path safety, Unicode and case collisions, file mode, size, secrets, publication hazards, UTF-8, JSON and JSONL | Path inventory and changed blobs at each step | Full tracked snapshot and reachable identities | Full again |
| Links, authority quartet, supersession, project gates, admission, source and run transitions, closures, frozen publications and evaluation readiness | Project graph, links, boundary flags, changed closeout and semantic review | Full graph, historical controls and base-to-head checks with pinned main | Full graph and main or first-parent checks |
| Routing, registered roots, descriptors, topology, obligations and missing entrypoints | Root identity, allowed descriptor and projected routing | Both registries, catalogs, five output digests, exact topology and obligations | Full again |
| Character discovery, schema, anchors, generated pages, reconstruction histories and currentness | Changed evidence, shared subjects, evaluation declarations and repair exclusions | Full discovery and reconstruction validators, generation checks, isolation, published history and notices | Full again, reconcile later staleness under existing evaluator rules |
| Migration archive, authority epoch, crosswalk closure, native Sheets and TSVs, protected hashes, workflow contracts and exceptions | Exclude changes outside the analytical route | All current validators including the train control | Full again |
| Study-specific checks including PACTRIH history, ledger immutability, assessment release and pins | Owner-only work excluded, PACTRIH stays off train | Complete maintenance validator and study regressions | Full again against integrated history |
| Regression and whitespace | Local routing and evaluation regressions, member whitespace and existing trusted push suite including routing preflight and applicable confinement | Every discovered test via `audit_execution.py`, no skips, exact workflow whitespace command | Same full suite and whitespace, unchanged weekly audit |

`Analytical author validation` is local and has no status-writing path. The existing push audit, housekeeping preflight, child dispatch and serial behavior remain required as applicable. The initial savings come from avoiding per-member reconciliation pushes and serial main cycles. Removing existing push tests would be a separate change. Only `Repository integration audit` from the accepted Actions reporter and workflow on the exact push may certify B or C. Required checks must be successful, never pending, skipped, neutral, cancelled, timed out, stale or absent. Compare the latest matching push, run attempt, event, workflow bytes and ID, actor, repository, branch, reported SHA and result. A dispatch receipt is never a train B or C receipt.

For every provider receipt, check the audit and reporter jobs on that exact attempt. Require the accepted steps in order, every job and step completed successfully, and a positive regression count with zero failures, errors or skips in the trusted status. Unavailable counts or an incomplete jobs inventory block admission. The manifest retains both job IDs and the count. For a generated dispatch the job SHA is the trusted dispatcher on main. The title and reported status bind the audited child.

Require the same audit tools, workflows, policies, schemas, controls, instructions and attributes as the base. If these inputs changed since a member diverged, refresh it through the usual author route. A local full audit verifies dependency versions, pins the main and live discovery inputs, checks the full history and detached checkout, and writes separate logs and hashed reports outside Git. Install from the hash-locked requirements before invoking it. Installed version strings alone cannot prove package origin.

The local harness passes no provider or review credential to the validators or test suite. It disables Git object replacement for audit commands and rejects replacement refs in the audited checkout before and after the suite. Independent test repositories retain normal Git behavior so they can exercise the immutable reader's own replacement-ref defense.

The disposable planner caches only raw blob bytes verified by the existing Git reader under their complete object IDs. It clears the cache after a read takes it over 64 MiB. No decision survives between runs. Full tests remain unsharded. A later parallel experiment must bind identical checkout, history, environment and dependencies to every shard and compare the disjoint union of completed IDs against fresh complete discovery. Missing, duplicate, skipped or unsuccessful tests and failed shards block certification.

### Recovery and future activation decisions

- Eligibility and conflict exclusions name the PR and cause. Send an evidence break to discovery, an ambiguous interpretation or boundary change to the owner, and an authored conflict to the author or CI agent. A rerun starts a new observation cycle. Never clear a hold as part of a retry.
- A construction failure may probe two disjoint halves for up to two minutes within the 15-minute planning budget. An attributable local validation failure may probe two halves within the remaining one-hour audit budget and at most 20 minutes of that budget. If the previous attempt already cost more than the time left, record the deferral and stop. Singletons are diagnostic only. A timeout, infrastructure error, provider failure, absent evidence, lost reservation or race stops the attempt. Inspect the saved combination and logs. Do not automatically replay an uncertain write.
- For a pilot, first verify the accepted tool tree, dependency lock, control and workflows on fresh green main. Reconfirm owner-only access, installations, deploy keys, invitations, runner availability and actual token permissions. Provision the repository-scoped owner identity with Contents and Pull requests write and Actions, Commit statuses and Administration read. Administration read is needed for the access and no-bypass proof. An unreadable control blocks a train even if serial stewardship has a narrower exception.
- Require owner approval of a dedicated staging branch and aggregate PR class, and a separate change to add only `integration-train/**` to the trusted full push workflow. Update the workflow binding and require authenticated membership and union verification before publication and again before the merge. Retain strict main ruleset `25199066`, Actions integration `15368`, workflow `347147204` and the exact required context. No bypass, replacement check, schedule or protection relaxation is proposed.
- Reconcile the continuing-ref ruleset `25700804` with the [branch policy](BRANCH_LIFECYCLE.md), including protection against deletion and non-fast-forward updates of staging refs. A disabled rule or unverifiable bypass list blocks the handoff. Approve a staging retention procedure separately.
- Put all writers, including serial, manual and cloud callers, behind one durable, owner-controlled reservation before any pilot. The rehearsal models atomic creation on a single shared store. Separate runner disks and Actions concurrency alone cannot serialize cloud writers. Require a fenced coordinator or sole credential broker, an immutable journal keyed by admission and no automatic orphan expiry. A crash after a request leaves the reservation held until an operator checks the actual PR and main. There is no production adapter in this change.
- Require explicit owner acceptance of the reserved plan and its exact successful staging receipt. Recheck main, staging, all members, rulesets and reviews immediately before the protected [merge request](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request) with `sha` equal to the staging head and `merge_method` equal to `merge`. [Strict up-to-date protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-status-checks-to-pass-before-merging) closes the base race. A changed base requires rebuilding.
- The endpoint cannot compare all constituent refs or labels atomically. An amendment cannot enter an already pinned tree. Any observed draft, hold, revocation or amendment cancels admission. A hold placed after the final read could still arrive too late. Retain manual owner acceptance and prohibit autonomous apply until an owner-approved freeze or broker serializes admissions, holds and amendments through the write. If the owner cannot accept the residual window, use serial integration.
- Persist `merge_requested` before requesting a merge. Record `integrated_unverified` immediately after confirmation. Verify exact parent order, tree and constituent ancestry. Await the successful full main push audit. On failure, uncertainty or timeout stop every writer, preserve the reservation and repair forward. Only afterwards inspect constituent PRs, preserve every branch and report only the pinned heads. An advanced branch keeps its new work. Never close by assumption.
- Pilot only two or three independent PRs. Monitor waiting age, exclusions, conflicts, aborts, generated drift, audit times, test counts, sync pushes, post-main failures and unresolved PRs. Disable the pilot on any mismatch and resume serial operation only after green main and reservation reconciliation. Keep existing holds. No automatic subset, force push, revert or branch deletion.

Tier C reuse is outside this feature. Any later proposal must classify deterministic checks individually and authenticate the same validator and configuration, full dependency and input digests, runner image, event and policy. Missing or unverifiable entries are misses. An identical tree alone cannot prove ancestry, publication history, first-parent transitions, changed evidence or the actual main status. Keep those checks live and seek separate owner approval for any reuse.
