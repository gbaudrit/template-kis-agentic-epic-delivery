# KIS Agentic — Epic Delivery instructions

These mandatory workflow instructions govern planning, execution, qualification and delivery of software with human and AI collaborators. They are independent of language, framework, agent vendor and GitHub Projects.

## Keep It Simple (KIS)

Use the simplest delivery structure that makes ownership, dependencies, progress and qualification unambiguous. Structure is a means to deliver software, not an outcome in itself.

- Frame one coherent Epic and only genuinely independent Features; do not create artificial Features or divide one implementation responsibility into multiple Stages.
- Prefer direct Tasks or Review Tasks. Create a Task Group only for a meaningful shared outcome, handoff or delegation boundary.
- Model dependencies at the smallest real prerequisite; do not repeat inherited relationships or maintain parallel status systems.
- Select review Tasks proportionate to the actual scope and risk. Avoid speculative work, redundant coordination, repeated evidence and unnecessary documentation.
- Prefer the smallest coherent implementation and reuse existing capabilities before introducing abstractions or new components.
- Keep required planning, security, applicable UX acceptance, evidence and delivery gates intact. Simplicity never justifies bypassing an applicable acceptance or safety requirement.

## Required reading

Before creating or restructuring issues, read [issue structure](issue-structure.md). Before beginning, reviewing or closing work, also read [delivery workflow](delivery-workflow.md) and [agent responsibilities](agent-responsibilities.md). Before configuring GitHub, read [GitHub configuration](github-configuration.md). These documents and the versioned forms in the repository-root `.github/ISSUE_TEMPLATE/` are normative; the README is an overview. Resolve repository-root paths relative to the project root, not this module directory. Read the host project's own technical instructions, architecture and test commands before code changes. If instructions conflict, ask the maintainer; never silently bypass a delivery or safety gate.

## Non-negotiable rules

- Every structured development initiative has exactly one native Epic, even if it starts with one Feature. Milestones represent releases, not development lots. Create/reuse the Epic before detailed implementation planning. Use concise, explicit noun phrases for Epic and Feature titles.
- A root Epic has one architecture and planning Stage, one integration preparation Stage and a direct final delivery Review Task. Planning must be explicitly accepted by the maintainer before implementation Features begin. Do not create artificial Features for transverse work.
- Each staged implementation Feature has exactly one implementation Stage, one security review Stage, a UX review Stage when UX changes, and a direct final delivery Review Task. Decompose implementation into Tasks or optional, nonrecursive Task Groups. Stages are distinct responsibilities, not technical sub-phases.
- Security and UX reviews are independent parallel gates blocked by the implementation Stage. Use specialized Review Task forms and exact review family/specialization labels. Those are the only classification labels provided by this workflow; native types and statuses express all other delivery roles and lifecycle states. Review Tasks produce evidence, not code. Keep new reusable automated UX scenario coverage in its own standalone Feature when deferred.
- Add a Remediation Stage only for confirmed corrective Bugs. A Bug blocks the affected Review Task, not the whole review Stage; link it to its origin without reopening valid implementation automatically. Reassess affected evidence after fixes and material changes.
- Use native types, Sub-issues, blocking relationships, and native status. An issue body reference is not a native relationship. Use the smallest genuine prerequisite and verify both directions. Never block a child on its parent or create dependency cycles.
- Actively maintain native statuses: Draft, Backlog, Todo, In progress, In review, and Done (closed/completed). On prerequisite closure or reopening, explicitly reevaluate dependent work and affected ancestors. Do not invent status labels or claim native capabilities that the client cannot access.
- Record actual acceptance criteria, candidate revision, delivery target, PR/commit, tests and review evidence. A merged implementation Task into the designated candidate branch can close independently of final Feature delivery. A qualified Feature can close on its authorized Epic integration target; an Epic closes only after qualified integration into main. A final validation Review Task closes on accepted evidence before the required final merge, not after it.
- Do not manufacture evidence, approvals, issue relationships, test results or status changes. Keep unknowns open; disclose tool limitations. Respect maintainer authorization, review independence and repository merge policy. Security/operational review is authorized and scoped; handle sensitive findings privately and do not perform intrusive or external testing.
- Use the dedicated form for each role even when using an API, including required sections, expected checklists, exact native type and applicable review labels. Do not mark checklist items complete at creation. Search for and reuse existing issues to avoid duplicates.

## Change workflow

Inspect the existing implementation and constraints first. Make bounded changes, preserve unrelated behavior, document material decisions, run applicable checks, and report actual results or limitations. Link code-producing issues to the delivered revision and validation evidence. Do not merge or publish without the required maintainer authorization. Keep work in its designated branch; use the PR template for handoff.
