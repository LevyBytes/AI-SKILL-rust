# Guidelines before and while you write code with an LLM

## Before you write code

Start with one PR at a time.
Keep your changes small enough that you and your reviewer can understand every part of them.
Go slow.

Do not use an LLM for `E-easy` issues; those are meant for you to write the code yourself.
Ask first before working on an `E-mentor` issue; mentors may not want to work with LLM-generated code.

Determine whether this is a *useful* and *well-scoped* change.
For example:

- Search for related issues and PRs.
- Find relevant code, tests, git history, and Zulip discussion.
- If this is a cross-cutting change, consult the [pull request guidance](../../getting-started/pull-requests.md#pull-requests).
- [Make the smallest change that fixes the problem](https://google.github.io/eng-practices/review/developer/small-cls.html).
  Do not combine it with unrelated refactors or cleanups.

## While working

When fixing a bug, verify that your test fails before and succeeds after your change.
Consult [adding new tests](../../building-and-debugging-rustc/testing-the-compiler/adding-new-tests/choosing-a-kind-of-test.md) and [best practices](../../building-and-debugging-rustc/testing-the-compiler/best-practices/writing-for-the-next-contributor.md) for test procedures.
Tests are absolutely required; either existing tests or new tests you write.
Untested LLM PRs will not be merged.

Mass renames or rewrites should *strongly* prefer using a proper syntax rewrite tool, such as [`ast-grep`](https://astgrep.com/).
You may use an LLM for generating the instructions for that tool, but you should be very cautious about performing the rewrite directly with an LLM.

Consider [performance](../../building-and-debugging-rustc/testing-the-compiler/performance-testing.md#performance-considerations) as you write.

Think before adding dependencies;
consult our [guidance for new dependencies](../../building-and-debugging-rustc/crates-io-dependencies.md).

Verify your understanding against the existing code, documentation, and tests.
You can get better advice from your LLM by telling *it* to read the relevant materials.
Do not rely on the LLM as a source of truth.

## Write maintainable code

Treat generated code as a *draft*, not a final product.
Follow our [correctness and maintainability conventions](../coding-conventions/coding-for-correctness.md).

Avoid unnecessary abstractions and compatibility layers.
Rustc does not have a stable API; you do not need to preserve backwards compatibility for internal compiler APIs.

## Commit structure

See ["How to structure your PR"](../bug-reports-and-other-procedures.md).
Commit messages must be authored by you, not your LLM.

Source: [`writing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance/writing.md#before-you-write-code).
