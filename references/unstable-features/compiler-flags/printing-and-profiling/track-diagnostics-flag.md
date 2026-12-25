# `-Z track-diagnostics` compiler flag

This feature is perma-unstable and has no tracking issue.

------------------------

This flag prints the source code span in the compiler where a diagnostic was generated, respecting [`#[track_caller]`](../../../language/attributes/code-generation/the-track-caller-attribute.md#the-track_caller-attribute). Note that this may be different from the place it was emitted.
For full documentation, see [the rustc-dev-guide](../../../compiler-development/building-and-debugging-rustc/debugging-the-compiler/error-creation-location.md).

Source: [`track-diagnostics`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/track-diagnostics.html).
