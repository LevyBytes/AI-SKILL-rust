# `-Z treat-err-as-bug` compiler flag

This feature is perma-unstable and has no tracking issue.

------------------------

This flag converts the selected error to a [`bug!`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/macro.bug.html) call, exiting the compiler immediately and allowing you to generate a backtrace of where the error occurred.
For full documentation, see [the rustc-dev-guide](../../../compiler-development/building-and-debugging-rustc/debugging-the-compiler/backtrace-of-an-error-or-delayed-bug.md#getting-a-backtrace-for-errors).

Note that the compiler automatically sets `RUST_BACKTRACE=1` for itself, and so you do not need to set it yourself when using this flag.

Source: [`treat-err-as-bug`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/treat-err-as-bug.html).
