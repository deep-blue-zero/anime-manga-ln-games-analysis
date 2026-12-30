# GitHub Pages publication

This policy permits one workflow, `.github/workflows/pages.yml`, to publish a few accepted, already public files from `main` as a GitHub Pages site. It covers hosting only. A hosted page is a copy for reading. It holds no analytical authority, accepts no score and admits no source.

The site is at `https://deep-blue-zero.github.io/anime-manga-ln-games-analysis/`, with the PACTRIH Interactive Ethical Atlas at `pactrih/`.

## What may be published

[`pages-publication.json`](../repository-controls/pages-publication.json) is the complete allowlist. Each entry under `surfaces` names one tracked file, the release manifest that records its accepted size and SHA-256, and its published path. The file is published byte for byte. `generated_files` lists the only other output: a navigation page and a provenance record, both written during the run and never committed.

Nothing else may be published: no separate dataset, assessment record, source media, other repository file or directory. The first and only surface is the PACTRIH atlas, which already contains the scores it displays.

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

## Activation

The owner does this once, before or after merging the workflow. Until Pages is on, the deploy job fails with a message saying so and nothing else is affected.

1. **Settings → Pages → Build and deployment → Source:** choose **GitHub Actions**.
2. **Settings → Environments → `github-pages` → Deployment branches and tags:** confirm that only `main` is allowed. GitHub normally sets this when Pages is turned on.
3. **Actions → Publish GitHub Pages → Run workflow** on `main`, or wait for the next merge.

Adding required reviewers to the environment is optional. It would hold every deployment until the owner approves it.

The owner completed these steps on 2026-12-29. [Run 52607017899](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52607017899) made the first deployment, from commit `5102abc4b831cb586a64d80c52d9e1a809310d37` with dataset v37. The three public files matched the staged bytes, a sample of unpublished repository paths returned 404, and the atlas passed the study's browser check at its public address.

## How a run works

`tools/validate_repository.py` binds this shape, so a pull request that widens it fails its audit. The same check stages the site from every audited snapshot, so a release that could not be deployed fails before it merges.

| Job | What it does | Token |
| --- | --- | --- |
| `build` | Checks out the exact commit and requires its successful audit. Runs the [PACTRIH build, validation and tests](../../studies/pactrih-ethical-topology/scripts/README.md) and requires an unchanged checkout. `tools/stage_pages_site.py` then writes the allowlisted files into a new directory, which alone is uploaded | `contents: read`, `statuses: read` |
| `deploy` | Confirms the commit is still the head of `main`, then deploys the uploaded directory | `pages: write`, `id-token: write` |
| `verify` | Fetches each public page without credentials and compares its SHA-256 with the staged file | none |

The staged directory holds three files:

| Published path | Content |
| --- | --- |
| `pactrih/index.html` | The exact bytes of `studies/pactrih-ethical-topology/interactive/atlas.html` |
| `index.html` | Links to the atlas, its source, manifest, license and commit |
| `release.json` | Source commit, dataset and atlas versions, release date, size and SHA-256 |

To reproduce the site locally, run `python tools/stage_pages_site.py --commit <full SHA> --output <new directory>`. Serve it only on `127.0.0.1`. A browser also asks the domain root for `/favicon.ico` and logs a 404; the atlas itself requests nothing.

## Adding a surface

1. Get the owner's approval for the exact file and its published path.
2. Add one entry to `surfaces`. Its release manifest must record the file's size and SHA-256, the dataset and atlas versions, and the release date.
3. Add that surface's own release checks to the `build` job and to the commands the validator requires.
4. Update the tests that pin the approved surfaces, and check the page in a real browser under the project path.

## Failure and removal

- **A run that fails or is skipped before the deploy step** publishes nothing. The last deployment stays up, so the site can lag `main`.
- **A failed `verify` job** means the public pages did not match the staged files. The new files may already be live. Open the site's `release.json` to see which commit it serves before deciding anything.
- **A run of quick merges** can delay an update. Merges may land before `main`'s own audit of the previous one finishes, and only the current head is deployed. The last merge in the run publishes everything once its audit passes.

Repair forward. To correct a published release, merge a corrected one. To take the site down, the owner unpublishes it in the Pages settings and disables the workflow.
