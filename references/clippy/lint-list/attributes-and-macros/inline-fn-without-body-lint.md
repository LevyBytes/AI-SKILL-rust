# `clippy::inline_fn_without_body` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: use of `#[inline]` on trait methods without bodies

## What it does

Checks for `#[inline]` on trait methods without bodies

## Why is this bad?

Only implementations of trait methods may be inlined.
The inline attribute is ignored for trait methods without bodies.

## Example

```rust,no_run
trait Animal {
    #[inline]
    fn name(&self) -> &'static str;
}
```

Source: [`inline_fn_without_body.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inline_fn_without_body.rs#L8).
