# `Vec<u8>`: writing bytes through `Write`

## `Write` for `Vec<u8, A>`

```rust
impl<A: Allocator> Write for Vec<u8, A>
```

Stable since 1.0.0.

Write is implemented for `Vec<u8>` by appending to the vector.
The vector will grow as needed.

## Implementation header

```rust
impl<A: Allocator> Write for Vec<u8, A>
```

Source: [`impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/impls.rs#L396), [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
