# `alloc::alloc` module and its `Global` allocator

## `alloc::alloc` module

Module `alloc::alloc`. Stable since 1.28.0.

Memory allocation APIs

## `Global` struct

```rust
pub struct Global;
```

`std::alloc::Global`, also `alloc::alloc::Global`. Stable since 1.100.0.

A wrapper for the global allocator.

This type implements the [`Allocator`](../../core/alloc/allocator-trait/allocator-trait.md) trait by forwarding calls
to the allocator registered with the `#[global_allocator]` attribute
if there is one, or the `std` crate’s default.

`Global` is not "the global allocator", but a wrapper for it.
If the global allocator used `Global`, it would call itself recursively.
To avoid this, `Global` does not implement [`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md).

Similar to [`alloc`](alloc-function.md), [`dealloc`](dealloc-function.md), and the other global allocation functions,
when and how calls are forwarded to the allocator registered with
`#[global_allocator]` is unspecified. See their safety docs for more information.

In particular, even if you know which allocator was registered
as the global allocator, calling it directly is not the same as calling
`Global`. You cannot deallocate memory from one using the other.

`Global` must be treated like an opaque allocator that only guarantees the contract
described in the docs of [`Allocator`](../../core/alloc/allocator-trait/allocator-trait.md), as well as the following:

* All instances of `Global` are [*equivalent*](../../core/alloc/allocator-trait/equivalent-allocators.md#equivalent-allocators).
* Allocations from `Global` are only invalidated by calls to de-/reallocating functions.
  If no such call is made, then the allocation will live for the rest of the program.
* The global allocation functions in the `alloc` module are equivalent to the
  methods on `Global`, except that they disallow zero-sized allocations, and implicitly
  ignore any returned excess size.
  In particular, you may deallocate memory from [`alloc::alloc`](alloc-function.md) using
  `Global.deallocate` and vice-versa.

Note that the current implementation of `Global` does not take advantage of
some features of [`Allocator`](../../core/alloc/allocator-trait/allocator-trait.md), such as zero-sized allocations (which currently
return a dangling pointer) and overallocating.
This may change in the future. You must not rely on it for correctness!

### Trait implementations

```rust
impl Clone for Global
impl Default for Global
impl Copy for Global
impl Debug for Global
impl AllocatorClone for Global
impl StaticAllocator for Global
impl Allocator for Global
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Box<U>> for Box<T, Global>
```

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/alloc.rs).
