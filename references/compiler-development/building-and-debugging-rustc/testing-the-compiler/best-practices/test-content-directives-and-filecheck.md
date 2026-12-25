# Test content, compiletest directives and FileCheck best practices

## Test content

- Try to make sure the test is as minimal as possible.
- Minimize non-critical code and especially minimize unnecessary syntax and type
  errors which can clutter stderr snapshots.
- Use `#![allow(...)]` or `#![expect(...)]` to suppress unrelated warnings.
- Where possible, use semantically meaningful names (e.g. `fn bare_coverage_attributes() {}`).

## Compiletest directives

See [compiletest directives](../compiletest/test-directives/directive-syntax-and-listing.md) for a listing of directives.

- For `ignore-*`/`needs-*`/`only-*` directives, unless extremely obvious,
  provide a brief remark on why the directive is needed. E.g. `"//@ ignore-wasi (wasi codegens the main symbol differently)"`.
- When using `//@ ignore-auxiliary`, specify the corresponding main test files,
  e.g. ``//@ ignore-auxiliary (used by `./foo.rs`)``.

## FileCheck best practices

See [LLVM FileCheck guide](https://llvm.org/docs/CommandGuide/FileCheck.html) for details.

- Avoid matching on specific register numbers or basic block numbers unless
  they're special or critical for the test.
  Consider using patterns to match them where suitable.

> **TODO**
>
> Pending concrete advice.

Source: [`best-practices`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/best-practices.md#test-content).
