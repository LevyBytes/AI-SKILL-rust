# `clippy::expl_impl_clone_on_copy` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: implementing `Clone` explicitly on `Copy` types

## What it does

Checks for explicit `Clone` implementations for `Copy`
types.

## Why is this bad?

To avoid surprising behavior, these traits should
agree and the behavior of `Copy` cannot be overridden. In almost all
situations a `Copy` type should have a `Clone` implementation that does
nothing more than copy the object, which is what `#[derive(Copy, Clone)]`
gets you.

## Example

```rust,ignore
#[derive(Copy)]
struct Foo;

impl Clone for Foo {
    // ..
}
```

Source: [`derive/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derive/mod.rs#L125).
