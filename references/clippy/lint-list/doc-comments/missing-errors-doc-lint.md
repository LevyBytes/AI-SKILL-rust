# `clippy::missing_errors_doc` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.41.0.

Message: `pub fn` returns `Result` without `# Errors` in doc comment

## What it does

Checks the doc comments of publicly visible functions that
return a `Result` type and warns if there is no `# Errors` section.

## Why is this bad?

Documenting the type of errors that can be returned from a
function can help callers write code to handle the errors appropriately.

## Examples

Since the following function returns a `Result` it has an `# Errors` section in
its doc comment:

```rust,no_run
# use std::io;
/// # Errors
///
/// Will return `Err` if `filename` does not exist or the user does not have
/// permission to read it.
pub fn read(filename: String) -> io::Result<String> {
    unimplemented!();
}
```

## Configuration

- [`check-private-items`](../../configuration/lint-configuration/documentation-and-comments/missing-documentation-checks.md#check-private-items) (default: `false`)

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L423).
