# `clippy::test_attr_in_doctest` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.76.0.

Message: presence of `#[test]` in code examples

## What it does

Checks for `#[test]` in doctests unless they are marked with
either `ignore`, `no_run` or `compile_fail`.

## Why is this bad?

Code in examples marked as `#[test]` will somewhat
surprisingly not be run by `cargo test`. If you really want
to show how to test stuff in an example, mark it `no_run` to
make the intent clear.

## Examples

```rust,no_run
/// An example of a doctest with a `main()` function
///
/// # Examples
///
/// ```
/// #[test]
/// fn equality_works() {
///     assert_eq!(1_u8, 1);
/// }
/// ```
fn test_attr_in_doctest() {
    unimplemented!();
}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L607).
