# Assessment system

Question banks contain stable IDs, types, prompts, correct answers, explanations, difficulty, lesson links and learning-objective IDs. MCQs in `assessment-bank.json` have zero-based `correctOption` and explicit distractors. Output-prediction questions are open response. Coding, mathematical and debugging items are exercises; a textual solution is an answer key, not an automated grader.

`assessments.json` assembles banks by question ID. First-two-week, Python module and cumulative tests are published; later weekly tests are planned rather than filled with trivial placeholders. Week 2 intentionally revisits week 1. Do not count reused questions as new bank items. Tests are not psychometrically validated credentials.

Attempt before reading answers. For coding tasks, show the contract, a normal example, boundary cases and expected failure cases. For mathematics, credit a correct derivation even with an isolated arithmetic slip; do not award full credit to an unexplained formula. For debugging, show the failing input, root cause, repair and regression assertion.

Examples in `*-examples.json` are trusted repository-authored execution fixtures, not learner submissions. `validate.py --execute` launches them locally; it is not an execution sandbox and must never be connected to user-uploaded code.

Each lesson also includes an interview prompt and answer guidance. For mock interviews, select one Python prompt, one derivation and one system-evaluation prompt; ask for assumptions and a counterexample. A complete role-specific mock interview bank remains planned.
