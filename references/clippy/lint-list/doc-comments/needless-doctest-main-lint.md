# `clippy::needless_doctest_main` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.40.0.

Message: presence of `fn main() {` in code examples

## What it does

Checks for `fn main() { .. }` in doctests

## Why is this bad?

The test can be shorter (and likely more readable)
if the `fn main()` is left implicit.

## Examples

```rust,no_run
/// An example of a doctest with a `main()` function
///
/// # Examples
///
/// ```
/// fn main() {
///     // this needs not be in an `fn`
/// }
/// ```
fn needless_main() {
    unimplemented!();
}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L531).
