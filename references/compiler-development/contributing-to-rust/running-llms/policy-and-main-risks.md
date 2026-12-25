# Working with LLMs: where the policy is and which risks matter

This section is a list of guidelines for working with LLMs, as well as a summary of the moderation policy.
This is not the policy itself; see [Forge](https://forge.rust-lang.org/policies/llm-usage.html).
If the two conflict, Forge is canonical.

If you are writing code using an LLM, see Writing LLM-created code.
If you are reviewing LLM-created code, or reviewing using an LLM, see [Reviewing with LLMs](using-an-llm-to-review-code.md).

## Writing LLM-created code

LLMs are a valuable tool, but one that is easy to misuse.
The main risks are **overwhelming volume** and **lack of understanding**.
When writing your PR, keep in mind that there is a person on the other end who needs to review and understand your change,
and that other people in the project will need to read your code for years to come.
Help us out by making your change small, targeted, and high-quality.

Keep in mind this quote:

> Programs must be written for people to read, and only incidentally for machines to execute.
> - Harold Abelson and Gerald Jay Sussman, [*Structure and Interpretation of Computer Programs*](https://web.mit.edu/6.001/6.037/sicp.pdf)

## LLM policy

See [Forge](https://forge.rust-lang.org/policies/llm-usage.html).

Source: [`llm-guidance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance.md), [`writing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance/writing.md).
