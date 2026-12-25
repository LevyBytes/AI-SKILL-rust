# `Vec`: using a custom allocator with `new_in` and `allocator`

## `new_in`

```rust
pub fn new_in(alloc: A) -> Self
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.100.0; const is nightly-only: `allocator_ext`.

Constructs a new, empty `Vec<T, A>`.

The vector will not allocate until elements are pushed onto it.

### Examples

```rust
use std::alloc::System;

let vec: Vec<i32, System> = Vec::new_in(System);
```

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.100.0; const is nightly-only: `const_heap`.

Returns a reference to the underlying allocator.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1028).
