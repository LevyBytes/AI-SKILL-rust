# `clippy::needless_maybe_sized` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.81.0.

Message: a `?Sized` bound that is unusable due to a `Sized` requirement

## What it does

Lints `?Sized` bounds applied to type parameters that cannot be unsized

## Why is this bad?

The `?Sized` bound is misleading because it cannot be satisfied by an
unsized type

## Example

```rust
// `T` cannot be unsized because `Clone` requires it to be `Sized`
fn f<T: Clone + ?Sized>(t: &T) {}
```

Use instead:

```rust
fn f<T: Clone>(t: &T) {}

// or choose alternative bounds for `T` so that it can be unsized
```

Source: [`needless_maybe_sized.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_maybe_sized.rs#L10).
