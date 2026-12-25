# `std::alloc::GlobalAlloc` trait, its safety contract and re-entrance, and the `core::alloc` module

## `std::alloc::GlobalAlloc` trait

```rust
pub unsafe trait GlobalAlloc
```

`std::alloc::GlobalAlloc`, also `core::alloc::GlobalAlloc`.

Stable since 1.28.0.

A memory allocator that can be registered as the standard library’s default
through the `#[global_allocator]` attribute.

Some of the methods require that a memory block be *currently
allocated* via an allocator. This means that:

* the starting address for that memory block was previously
  returned by a previous call to an allocation method
  such as `alloc`, and

* the memory block has not been subsequently deallocated, where
  blocks are deallocated either by being passed to a deallocation
  method such as `dealloc` or by being
  passed to a reallocation method that returns a non-null pointer.

### Example

The full example is in [global-alloc-trait-example.rs](../../../../assets/core/global-alloc-trait-example.rs), 60 lines. It is marked `standalone_crate` upstream.

#### Implementation for `A`

```rust
impl<A> GlobalAlloc for A where A: GlobalAllocator + ?Sized
```

Stable since 1.28.0.

Allows all [`GlobalAllocator`](../global-allocator-trait.md)s to be used with the legacy `GlobalAlloc` interface.

## Safety

The `GlobalAlloc` trait is an `unsafe` trait for a number of reasons, and
implementors must ensure that they adhere to these contracts:

* It is undefined behavior for the allocator to read, write, or deallocate any memory that
  is *currently allocated*. This memory is owned by the user, the allocator must not touch it.

* It's undefined behavior if global allocators unwind. This restriction may
  be lifted in the future, but currently a panic from any of these
  functions may lead to memory unsafety.

* Callers of this trait are allowed to rely on the contracts defined on each method, and
  implementors must ensure such contracts remain true.

## Re-entrance

When implementing a global allocator, one has to be careful not to create an infinitely recursive
implementation by accident, as many constructs in the Rust standard library may allocate in
their implementation. For example, on some platforms, [`std::sync::Mutex`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) may allocate, so using
it is highly problematic in a global allocator.

For this reason, one should generally stick to library features available through
[`core`](../../core-crate.md), and avoid using [`std`](../../../std/std-crate-and-what-its-documentation-contains.md) in a global allocator. A few features from [`std`](../../../std/std-crate-and-what-its-documentation-contains.md) are
guaranteed to not use `#[global_allocator]` to allocate:

 - [`std::thread_local`](../../../std/macros/thread-local-macro.md),
 - [`std::thread::current`](../../../std/thread/current-and-current-id.md),
 - [`std::thread::park`](../../../std/thread/park-function.md) and [`std::thread::Thread`](../../../std/thread/thread-struct/thread-struct.md)'s [`unpark`](../../../std/thread/thread-struct/unpark.md) method and
   [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) implementation.

## `core::alloc` module

Module `core::alloc`. Stable since 1.28.0.

Memory allocation APIs

Source: [`global.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/global.rs#L189), [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs).
