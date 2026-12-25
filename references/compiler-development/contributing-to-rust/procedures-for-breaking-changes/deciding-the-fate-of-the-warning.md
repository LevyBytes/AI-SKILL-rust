# Stabilization of a breaking change: convert to error, revert or defer

After a change is made, we will **stabilize** the change using the same process
that we use for unstable features:

- After a new release is made, we will go through the outstanding tracking
  issues corresponding to breaking changes and nominate some of them for **final
  comment period** (FCP).
- The FCP for such issues lasts for one cycle.
  In the final week or two of the cycle, we will review comments and make a final determination:

  - Convert to error: the change should be made into a hard error.
  - Revert: we should remove the warning and continue to allow the older code to compile.
  - Defer: can't decide yet, wait longer, or try other strategies.

Ideally, breaking changes should have landed on the **stable branch** of the
compiler before they are finalized.

Source: [`bug-fix-procedure`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/bug-fix-procedure.md#stabilization).
