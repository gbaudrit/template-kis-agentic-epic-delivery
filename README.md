# Agentic Epic Delivery

A reusable GitHub-native delivery workflow for human-led multi-agent software development. Agents share an explicit issue hierarchy, real execution prerequisites, evidence-based completion gates and separate implementation and review responsibilities. No specific coding agent, language, framework or GitHub Project is required.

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

1. Copy the contents to your project, preserving its own technical instructions. If GitHub template mode has been enabled on this repo, you can also use GitHub's template creation flow.
2. Follow [GitHub configuration](docs/github-configuration.md) to install native types and Review Task labels, confirm supported native statuses and relationships, and enable the required issue features.
3. Give your planning agent [AGENTS.md](AGENTS.md) and an initial product need. Ask it to frame a root Epic first, not to start coding.
4. Approve the architecture and plan. Delegate by Stage/Task Group, monitor native statuses, and retain independent review and maintainer acceptance.
5. Validate and integrate qualified Features and the consolidated Epic; assign milestones only for planned deliveries.

## Reference

- [Issue structure, naming, form selection and native relationships](docs/issue-structure.md)
- [Delivery workflow, branch targets, status and closure gates](docs/delivery-workflow.md)
- [Agent responsibilities, review and remediation](docs/agent-responsibilities.md)
- [GitHub configuration](docs/github-configuration.md)
- [Issue forms](.github/ISSUE_TEMPLATE/) and [Review Task label manifest](.github/labels.json)
- [Live demonstration repository](https://github.com/gbaudrit/demo-agentic-epic-delivery)

This template was derived from the workflow practiced on Agentstration; see [provenance and license terms](NOTICE.md).
