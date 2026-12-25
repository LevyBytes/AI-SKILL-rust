# `[T]`: copying into a vector with `to_vec` and `to_vec_in`

## `to_vec`

```rust
pub fn to_vec(&self) -> Vec<T>
where
    T: Clone
```

`impl<T> [T]`. Stable since 1.0.0.

Copies `self` into a new `Vec`.

### Examples

```rust
let s = [10, 40, 30];
let x = s.to_vec();
// Here, `s` and `x` can be modified independently.
```

## `to_vec_in`

```rust
pub fn to_vec_in<A>(&self, alloc: A) -> Vec<T, A>
where
    A: Allocator,
    T: Clone
```

`impl<T> [T]`. Nightly-only: `allocator_ext`.

Copies `self` into a new `Vec` with an allocator.

### Examples

```rust
#![feature(allocator_ext)]

use std::alloc::System;

let s = [10, 40, 30];
let x = s.to_vec_in(System);
// Here, `s` and `x` can be modified independently.
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L372).
