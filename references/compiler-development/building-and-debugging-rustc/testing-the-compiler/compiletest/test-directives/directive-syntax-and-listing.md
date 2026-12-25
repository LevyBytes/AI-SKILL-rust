# Compiletest directives: syntax and where they are defined

Directives are special comments that tell compiletest how to build and interpret a test.
They may also appear in `rmake.rs` [run-make tests](../run-make-and-build-std-tests.md#run-make-tests).

They are normally put after the short comment that explains the point of this test.
Compiletest test suites use `//@` to signal that a comment is a directive.
For example, this test uses the `//@ compile-flags` command to specify a custom
flag to give to rustc when the test is compiled:

```rust,ignore
// Test the behavior of `0 - 1` when overflow checks are disabled.

//@ compile-flags: -C overflow-checks=off

fn main() {
    let x = 0 - 1;
    ...
}
```

Directives can be standalone (like `//@ run-pass`) or take a value (like `//@ compile-flags: -C overflow-checks=off`).

Directives are written one directive per line: you cannot write multiple
directives on the same line.
For example, if you write `//@ only-x86 only-windows`,
then `only-windows` is interpreted as a comment, not a separate directive.

## Listing of compiletest directives

The following is a list of compiletest directives.
Directives are linked to sections that describe the command in more detail if available.
This list may not be exhaustive.
Directives can generally be found by browsing the
`TestProps` structure found in [`directives.rs`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/compiletest/src/directives.rs) from the compiletest source.

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md).
