# `std::sync::atomic::Atomic<T>`: the generic type behind the aliases

`std::sync::atomic::Atomic`, also `core::sync::atomic::Atomic`.

```rust
#[repr(C)]
pub struct Atomic<T: AtomicPrimitive> { /* private fields */ }
```

Nightly-only: `generic_atomic`.

A memory location which can be safely modified from multiple threads.

This has the same size and bit validity as the underlying type `T`. However,
the alignment of this type is always equal to its size, even on targets where
`T` has alignment less than its size.

[Atomic and other types compared, and portability](../atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support atomic loads
and stores of `T`.

## Trait implementations

```rust
impl<T: AtomicPrimitive> Send for Atomic<T>
impl<T: AtomicPrimitive> Sync for Atomic<T>
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L384).
