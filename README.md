# KIS Agentic — Epic Delivery

A reusable GitHub-native delivery workflow for human-led multi-agent software development. Agents share an explicit issue hierarchy, real execution prerequisites, evidence-based completion gates and separate implementation and review responsibilities. No specific coding agent, language, framework or GitHub Project is required.

## Keep It Simple

KIS means selecting the simplest delivery structure appropriate to the initiative. Use only genuine Features, Stages, Tasks, optional Task Groups and dependencies. Keep necessary independent qualification and verified integration; avoid artificial decomposition or process for its own sake.

## Why this template?

Writing code is only one part of delivery. Multiple agents need a common definition of work, readiness, ownership, independently qualified evidence and actual integration. This template makes that coordination visible in GitHub and keeps milestones for releases.

## Anatomy of an Epic

```text
Epic: Bookmark collections
├── Stage: Bookmark collections architecture and planning
│   └── Task(s): frame constraints and Feature plan
├── Feature: Bookmark management
│   ├── Stage: Bookmark management implementation
│   │   ├── Task: Define the bookmark data model
│   │   └── Task Group (optional): Bookmark editing
│   │       ├── Task: Build the editor
│   │       └── Task: Add behavior tests
│   ├── Stage: Bookmark management security review
│   │   └── Review Task: Review bookmark input handling
│   ├── Stage: Bookmark management UX review (when applicable)
│   │   └── Review Task: Review bookmark user journey
│   ├── Stage: Bookmark management remediation (only if needed)
│   │   └── Bug: ...
│   └── Review Task: Validate bookmark management delivery
├── Stage: Bookmark collections integration preparation
│   └── Task(s): prepare integrated candidate and evidence
└── Review Task: Validate bookmark collections delivery
```

Architecture and planning blocks the implementation Features. For each Feature, implementation blocks security and UX review; the two reviews run independently. A blocking finding creates a Bug in Remediation and blocks the affected Review Task. Final delivery validation depends on all required direct Stages; Epic validation also depends on all required Features. Close only with verified evidence and the designated integration target.

A deferred automated UX coverage Feature, if needed, is separate from this hierarchy so that independently qualified implementation can close without waiting for new reusable test scenarios. Existing required tests and smoke checks are never deferred by default.

## Start here

1. Copy the `.agentic/epic-delivery/` module, the GitHub issue forms and configuration manifests, and `scripts/sync_labels.py` into your project. Merge the Epic Delivery entry into the root `AGENTS.md`; preserve any existing project instructions and other active workflows. If GitHub template mode has been enabled, you can also use its template creation flow. Do not overwrite conflicting repository files without review.
2. Follow [GitHub configuration](.agentic/epic-delivery/github-configuration.md) to install native types and Review Task labels, confirm supported native statuses and relationships, and enable the required issue features.
3. Give your planning agent [AGENTS.md](AGENTS.md), ensure it reads the [Epic Delivery workflow](.agentic/epic-delivery/INSTRUCTIONS.md), and provide an initial product need. Ask it to frame a root Epic first, not to start coding.
4. Approve the architecture and plan. Delegate by Stage/Task Group, monitor native statuses, and retain independent review and maintainer acceptance.
5. Validate and integrate qualified Features and the consolidated Epic; assign milestones only for planned deliveries.

## Modular installation

```text
AGENTS.md                          # shared entry point; merge with project instructions
.agentic/
  epic-delivery/
    INSTRUCTIONS.md                # mandatory workflow rules
    issue-structure.md
    delivery-workflow.md
    agent-responsibilities.md
    github-configuration.md
.github/                           # GitHub-native forms and configuration
scripts/sync_labels.py             # explicit label setup
```

Each future workflow can live in its own `.agentic/<workflow-name>/` module and register its own entry in `AGENTS.md`. Keep only project-specific rules and active workflow references in the root. The module contains the authoritative policy; do not duplicate it in agent-specific files.

## Agent compatibility

The repository has one shared entry point, `AGENTS.md`. The Epic Delivery policy lives in [`.agentic/epic-delivery/INSTRUCTIONS.md`](.agentic/epic-delivery/INSTRUCTIONS.md), not in vendor-specific instruction files. An agent must explicitly open it and the referenced documents before executing relevant work.

| Environment | How to load the shared entry point |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Reads repository `AGENTS.md` through its instruction discovery. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Current versions support `AGENTS.md` when project instruction settings allow it. If an existing `CLAUDE.md` takes precedence or an older version does not load it, import `@AGENTS.md` in that file or enable both instruction types in your client. |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/custom-instructions-support) | Supported agent modes, including Copilot CLI and cloud agent, can load `AGENTS.md`. Check the particular IDE or feature: some modes use `.github/copilot-instructions.md` and do not automatically load the shared file. For those modes, configure a small local adapter where supported, or explicitly supply the required instructions. |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | Add `AGENTS.md` to the configured context filenames if it is not already discovered. |

For Gemini CLI, merge the relevant setting into an existing user or project settings file (preserve other configured filenames and settings):

```json
{
  "context": {
    "fileName": ["AGENTS.md", "GEMINI.md"]
  }
}
```

No vendor-specific instruction files or settings are installed by this template. Verify the shared instructions are active in your session (for example via the agent's instruction/context inspection feature), then confirm the agent can open the active workflow and its references. Compatibility with a file name does not guarantee compliance or GitHub mutation capabilities.

## Reference

- [Epic Delivery instructions](.agentic/epic-delivery/INSTRUCTIONS.md)
- [Issue structure, naming, form selection and native relationships](.agentic/epic-delivery/issue-structure.md)
- [Delivery workflow, branch targets, status and closure gates](.agentic/epic-delivery/delivery-workflow.md)
- [Agent responsibilities, review and remediation](.agentic/epic-delivery/agent-responsibilities.md)
- [GitHub configuration](.agentic/epic-delivery/github-configuration.md)
- [Issue forms](.github/ISSUE_TEMPLATE/) and [Review Task label manifest](.github/labels.json)
- [Live demonstration repository](https://github.com/gbaudrit/demo-kis-agentic-epic-delivery)

## License

MIT — see [LICENSE](LICENSE).
