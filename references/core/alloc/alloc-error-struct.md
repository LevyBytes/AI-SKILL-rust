# `std::alloc::AllocError` struct

```rust
pub struct AllocError;
```

`std::alloc::AllocError`, also `core::alloc::AllocError`. Stable since 1.100.0.

The `AllocError` error indicates an allocation failure
that may be due to resource exhaustion or to
something wrong when combining the given input arguments with this
allocator.

## Trait implementations

```rust
impl Copy for AllocError
impl Clone for AllocError
impl StructuralPartialEq for AllocError
impl PartialEq for AllocError
impl Eq for AllocError
impl Debug for AllocError
impl Error for AllocError
impl Display for AllocError
```

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L32).
