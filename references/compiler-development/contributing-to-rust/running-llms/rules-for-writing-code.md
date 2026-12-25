# Rules for writing LLM-created code

## Before you write code

Before anything else, find a reviewer who volunteers to review your PR.
If you do not know where to find a reviewer, ask in [#llm-mentoring](https://rust-lang.zulipchat.com/join/rlfvpemsaacs3pfi6kwqnqjb/) on Zulip.
Your first message should say:

- your relevant experience, so we can find an issue that's suitable for you
- which problem (or kind of problem) you want to work on
- (optional) ideas you have so far for a solution
- (optional) how you expect to test your solution

Mentors are here to help.
Talking to them early helps you avoid wasted work.

## While working

Write your own doc-comments, `// SAFETY` comments, diagnostic wording, and soundness-critical code.
As before, you can use an LLM to review your work, but not to write it from scratch.
If you don't know what counts as soundness-critical, discuss it with your reviewer.

## When opening a PR

Disclose your use of LLMs, following the disclosure guidelines below.
Write the disclosure yourself.
You may use an LLM to privately review a disclosure you have written, but not to draft or rewrite it.

**Write your own PR description and comments**.
We want to hear from you, not from your agent.
LLM-created PR descriptions are banned.
LLM-created GitHub comments are banned.

Source: [`writing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance/writing.md#rules).
