# `clippy::non_canonical_clone_impl` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.72.0.

Message: non-canonical implementation of `Clone` on a `Copy` type

## What it does

Checks for non-canonical implementations of `Clone` when `Copy` is already implemented.

## Why is this bad?

If both `Clone` and `Copy` are implemented, they must agree. This can done by dereferencing
`self` in `Clone`'s implementation, which will avoid any possibility of the implementations
becoming out of sync.

## Example

```rust,ignore
#[derive(Eq, PartialEq)]
struct A(u32);

impl Clone for A {
    fn clone(&self) -> Self {
        Self(self.0)
    }
}

impl Copy for A {}
```

Use instead:

```rust,ignore
#[derive(Eq, PartialEq)]
struct A(u32);

impl Clone for A {
    fn clone(&self) -> Self {
        *self
    }
}

impl Copy for A {}
```

## Past names

- `clippy::incorrect_clone_impl_on_copy_type`

Source: [`non_canonical_impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_canonical_impls.rs#L15).
