# Tidy specific directives

The following directives control how the [tidy script](../../../../contributing-to-rust/coding-conventions/formatting-and-the-tidy-script.md) verifies tests.

- `ignore-tidy-target-specific-tests` disables checking that the appropriate
  LLVM component is required (via a `needs-llvm-components` directive) when a
  test is compiled for a specific target (via the `--target` flag in a `compile-flag` directive).
- [`unused-revision-names`](../revisions.md#ignoring-unused-revision-names) -
      suppress tidy checks for mentioning unknown revision names.

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#tidy-specific-directives).
