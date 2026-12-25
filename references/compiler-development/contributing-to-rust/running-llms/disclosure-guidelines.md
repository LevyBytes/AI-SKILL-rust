# Disclosure guidelines with good and bad examples

Disclose the *extent* and *purpose* of your LLM use.
We don't care which model you used, but we do care whether you used the LLM to implement the idea or to come up with it.

**Good** examples:

> LLM disclosure: I wrote the three commits by hand after viewing profiling data. I used an LLM to review the commits before submitting. The LLM identified that `ImplString::is_negative` was no longer used, so I removed that field by hand.

> Created with the help of an LLM, which:
> - traced the missing cache hits to the unconditional `return(pass)` by inspecting Fastly vs CloudFront headers,
> - reviewed the git history to understand why the snippet was added, and
> - made the VCL change.

**Bad** examples:

> 🤖 Generated with Claude Code

> `Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>`

Source: [`writing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llm-guidance/writing.md#disclosure-guidelines).
