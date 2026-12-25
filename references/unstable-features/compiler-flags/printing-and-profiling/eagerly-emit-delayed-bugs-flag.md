# `-Z eagerly-emit-delayed-bugs` compiler flag

This feature is perma-unstable and has no tracking issue.

------------------------

This flag converts all [`span_delayed_bug()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/struct.DiagCtxtHandle.html#method.span_delayed_bug) calls to [`bug!`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/macro.bug.html) calls, exiting the compiler immediately and allowing you to generate a backtrace of where the delayed bug occurred.
For full documentation, see [the rustc-dev-guide](../../../compiler-development/building-and-debugging-rustc/debugging-the-compiler/backtrace-of-an-error-or-delayed-bug.md#debugging-delayed-bugs).

Source: [`eagerly-emit-delayed-bugs`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/eagerly-emit-delayed-bugs.html).
