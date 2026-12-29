# GitHub Pages publication

This policy permits one workflow, `.github/workflows/pages.yml`, to publish a few accepted, already public files from `main` as a GitHub Pages site. It covers hosting only. A hosted page is a copy for reading. It holds no analytical authority, accepts no score and admits no source.

The intended address is `https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/`, with the PACTRIH Interactive Ethical Atlas at `pactrih/`.

## What may be published

[`pages-publication.json`](../repository-controls/pages-publication.json) is the complete allowlist. Each entry under `surfaces` names one tracked file, the release manifest that records its accepted size and SHA-256, and its published path. The file is published byte for byte. `generated_files` lists the only other output: a navigation page and a provenance record, both written during the run and never committed.

Nothing else may be published: no dataset, assessment record, source media, other repository file or directory. The first and only surface is the PACTRIH atlas.

## Conditions for every deployment

1. **Accepted `main` only.** The commit is the current head of `main` and has a successful `Repository integration audit`. A pull-request head, study branch, tag or superseded commit is never deployed.
2. **Fail closed.** The surface's own release checks pass, including its deterministic rebuild. The published bytes match both the commit and the release manifest. The staged directory holds exactly the allowlisted files. Any failure stops the run before upload and stays visible in the workflow log.
3. **No writes to Git.** The workflow never commits, pushes, regenerates a tracked file, or changes a score, assessment or manifest.
4. **Least privilege.** The default token permission is none. The build job reads contents and commit statuses. Only the deploy job has `pages: write` and `id-token: write`, and it checks out no repository code. The workflow uses no secret or personal token and accepts no free-form input.
5. **Pinned actions.** The only third-party actions are GitHub's `actions/upload-pages-artifact` and `actions/deploy-pages`, each pinned to a full commit SHA.
6. **Protected environment.** Deployment uses the `github-pages` environment, limited to `main`.
7. **Checked after publishing.** The run then fetches the public pages anonymously and fails if their bytes or recorded commit differ from what it staged.

The workflow runs after `main`'s audit succeeds, so a merged release reaches the site without a separate step. The owner may also dispatch it on `main`. It has no schedule and no pull-request trigger.

## What stays with the owner

- Turning Pages on or off, choosing its source, and configuring the `github-pages` environment.
- Merging any change to the allowlist, this policy, the workflow or the script that stages the site.
- Adding a surface. That takes a reviewed change to the allowlist naming the exact file, its release manifest and its path. Approval of one surface never extends to another.

This policy does not authorize an agent to change repository settings.

## Taking effect

Merging this policy approves the workflow but does not start it. The validator keeps refusing the file until a second owner-merged change adds, together, the workflow, its entry in `allowed_workflows` and the validator contract that enforces the conditions above. Deployment begins only once that change is on `main` and the owner has enabled Pages.

## Failure and removal

A failed or skipped run leaves the last successful deployment in place, so the site can lag `main` but does not break. The provenance record shows which commit is live.

Repair forward. To correct a published release, merge a corrected one. To take the site down, the owner unpublishes it in the Pages settings and disables the workflow.
