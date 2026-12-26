# GitHub configuration

The repository files define the workflow, but do not grant permissions or create account-level GitHub settings. Install the following before creating issues from forms. Use the actual target repository, not the upstream or template repository by mistake.

## 1. Repository and native types

Enable Issues and the relevant native issue features. Create or verify the exact native issue types defined in [issue-types.json](../../.github/issue-types.json) in the issue-type settings exposed by your GitHub account or organization. Do not create duplicates of Task, Bug or Feature. The colors are suggestions, not routing keys. Keep spelling and capitalization of `Review Task` and `Task Group`.

Enable private vulnerability reporting if available; otherwise agree a private reporting channel. The [security policy](../../SECURITY.md) applies regardless.

Native issue types, statuses, relationships and template selection may depend on the account and client capabilities. Check that the selected forms assign the intended types and labels. Every issue form fixes its native type; verify it after creation. If a capability is unavailable, report the gap; do not silently substitute status/type labels or claim native relationships exist.

## 2. Labels

The [label manifest](../../.github/labels.json) defines only Review Task families and their specializations. Native issue types and statuses provide the core classification and lifecycle. Project-specific labels such as area or priority are outside the template.

Install the manifest labels for Review Tasks. With authenticated GitHub CLI and Python 3, from the repository root:

```sh
python scripts/sync_labels.py OWNER/REPO
python scripts/sync_labels.py OWNER/REPO --apply
```

The first invocation prints the proposed changes without making writes. The second explicitly creates missing labels and updates matching labels in the selected repo; it never deletes labels or issues. The appropriate repository permissions are required. Validate labels afterwards in GitHub.

## 3. Forms and links

Merge the versioned forms into the default branch. The repository has dedicated Epic, Feature, Task, Task Group, Bug, implementation Stage, security, UX, remediation, planning, readiness and delivery forms. Select only applicable specialization forms; do not create every Review Task mechanically.

Verify actual Sub-issue links, issue dependencies (Blocked by/Blocking) and nonblocking references (Related to where available). Do not rely on issue bodies or project progress as enforcement. Configure branch protection and required checks according to the host repository's own policy, with explicit maintainer approval for integration.

## 4. Optional GitHub Projects

The native issue lifecycle is authoritative. A Project can show Type, Title, Assignees, Status, Linked pull requests, Sub-issues progress and Milestone. If the Project needs a separate display field, treat it as a synchronized view, not a second manual source of truth. Useful filter examples to try in your client:

- Type = Epic (portfolio), Type = Feature (delivery), Type = Stage (agent coordination).
- Type = Review Task; family labels `review:security`, `review:ux`, `review:readiness`, `review:delivery`.
- `review:delivery:feature` vs `review:delivery:epic`; `review:ux:accessibility` etc.
- Backlog vs Todo vs In progress vs In review vs closed Done.

## 5. Smoke-check the configuration

Create or select a disposable approved issue set on a test repository: parent, child and a separate prerequisite. Confirm types, native status and both relationship directions. Confirm your client can set statuses and that closing a prerequisite does not by itself replace the agent's readiness checks. Remove/close disposable records according to the maintainer's policy. Do not create test issues in a production repo without authorization.
