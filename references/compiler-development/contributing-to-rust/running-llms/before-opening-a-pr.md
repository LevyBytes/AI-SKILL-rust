# Before opening a PR: review and understand your own change

## Before opening a PR

Review your own PR before opening it: Does it make sense?
Can you tell what the goal of the PR is?
Does it achieve that goal?

Remove outdated or prototyping code and debugging.

Re-read the whole diff, *not* just your conversation with the agent.
Your reviewer is going to see your code, not your conversation.

[Run tests](../../building-and-debugging-rustc/testing-the-compiler/running-tests/whole-test-collection.md) to verify your change works.
Do NOT report which UI tests you ran in the PR description;
that's noise, since CI will run them anyway.
If you did manual testing or benchmarking, do report that,
but note that all LLM PRs must have automated tests.

[Review diagnostic snapshots](../../building-and-debugging-rustc/testing-the-compiler/adding-new-tests/ui-test-walkthrough-annotate-and-review.md#step-4-review-the-output);
don't simply `--bless` them away.

We recommend using a different model for adversarial local review before publishing your changes.
You're still responsible for reviewing your own changes yourself.

## Understand your own change

We want you to understand and be able to explain your own change and its edge cases.
Asking the LLM can be a starting point but it's not the same as explaining it yourself.

Try explaining your change to yourself before opening the PR.
For example, ask yourself:

- What is the original bug?
  When does it happen?
  How severe is it?
  What causes it?
- Why is this the right fix?
  Are there other fixes possible?
  What are their advantages or disadvantages?
- Are there any edge cases?
  Does your code handle them?
- Does the code have existing [invariants](https://brooker.co.za/blog/2023/07/28/ds-testing.html)?
  Did you preserve those invariants?
- What behavior is *unchanged*?
  What test establishes that?
- Why does your test trigger the bug?
- What are you still not certain about?

It's ok to be uncertain and to ask for help.
We would much rather help you because you're not sure than have you guess wrong and then have to reverse-engineer where you went wrong.

Source: [`writing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance/writing.md#before-opening-a-pr).
