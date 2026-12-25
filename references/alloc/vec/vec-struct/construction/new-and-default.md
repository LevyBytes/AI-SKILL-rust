# `Vec`: creating an empty vector with `new` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> Self
```

`impl<T> Vec<T>`. Stable since 1.0.0; const since 1.39.0.

Constructs a new, empty `Vec<T>`.

The vector will not allocate until elements are pushed onto it.

### Examples

```rust
# #![allow(unused_mut)]
let mut vec: Vec<i32> = Vec::new();
```

## `Default` for `Vec<T>`

```rust
impl<T> Default for Vec<T> {
    fn default() -> Vec<T>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty `Vec<T>`.

The vector will not allocate until elements are pushed onto it.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L470).
