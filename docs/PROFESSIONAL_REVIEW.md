# Professional execution and review

A role is a level of responsibility, not a reason to add artificial approval
clicks or a guarantee of expertise. Use the narrowest appropriate skill and
scale oversight to risk.

- **Junior / contributor:** reproduce the task, document evidence, preserve
  surrounding behavior, implement a scoped change and its targeted tests.
- **Mid-level / owner:** compare approaches, choose the simplest effective
  implementation, test meaningful positive and negative cases and communicate
  assumptions.
- **Senior / specialist:** review architecture boundaries, tradeoffs,
  observability, accessibility, security, performance and operational outcomes
  where relevant. Challenge excessive abstraction, needless boilerplate and
  arbitrary pattern use.
- **Lead / accountable owner:** clarify success criteria and risk ownership;
  approve release only within actual authority. Keep external prerequisites and
  exceptional risks explicit.
- **Independent reviewer:** validate the exact artifact rather than accepting
  the author's claim, record actual runtime tests and identify remaining gaps.

The verification loop is short: observe the real problem, define testable
criteria, implement, check, correct and recheck. A failed or unrun required
verification remains open. Do not repeat inconclusive loops without a new
hypothesis. A low-risk change need not involve five distinct people; a critical
change may require specialists, independent evidence and human sign-off.

For UI work, distinguish visual taste from accessibility and usability
requirements. Check actual responsive layouts, target sizes, states, contrast,
keyboard/screen-reader behavior, reduced motion and load/error feedback.
Use genuine content and proportionate motion; no misleading urgency or hidden
controls. For code, keep responsibilities clear, reuse semantic abstractions,
preserve security boundaries, and use higher-order functions, SOLID,
composition and extensions only when they improve clarity.

No skill may grant external access, authorize payments or override user
permissions. Never pretend synthetic tests certify a production system.
