# `std::alloc::GlobalAllocator` trait

```rust
pub unsafe trait GlobalAllocator: StaticAllocator + Sync + 'static
```

`std::alloc::GlobalAllocator`, also `core::alloc::GlobalAllocator`. Nightly-only: `allocator_ext`.

An [`Allocator`](allocator-trait/allocator-trait.md) that can be registered as the standard library’s default
through the `#[global_allocator]` attribute.

Types implementing this trait can be used as the default allocator for
memory allocations through `Box`, `Vec` and the collection types. For
instance, the `System` allocator implements this trait, and thus can be
explicitly set as the default like so:

```rust
use std::alloc::System;

#[global_allocator]
static ALLOCATOR: System = System;
```

The `Global` allocator forwards all memory allocation requests to the
`static` annotated with `#[global_allocator]`. Hence, `Global` does not
implement `GlobalAllocator` itself, as that would lead to infinite recursion.

## Note to implementors

This trait is used to prevent the infinite recursion that would occur if the
default allocator were to attempt to allocate memory through `Global` (and
thus from itself).

When to implement this trait:

* for custom global allocators that only use system memory allocation
  services.
* for allocators that wrap another allocator that implements `GlobalAllocator`.

When **not** to implement this trait:

* for wrappers of arbitrary allocators (which might end up being `Global`,
  leading to infinite recursion).

## Safety

When implementing a global allocator, one has to be careful not to create an infinitely
recursive implementation by accident, as many constructs in the Rust standard library may
allocate in their implementation. For example, on some platforms, [`std::sync::Mutex`](../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) may
allocate, so using it is highly problematic in a global allocator.

For this reason, one should generally stick to library features available through
[`core`](../core-crate.md), and avoid using [`std`](../../std/std-crate-and-what-its-documentation-contains.md) in a global allocator. A few features from [`std`](../../std/std-crate-and-what-its-documentation-contains.md) are
guaranteed to not use `#[global_allocator]` to allocate:

 - [`std::thread_local`](../../std/macros/thread-local-macro.md),
 - [`std::thread::current`](../../std/thread/current-and-current-id.md),
 - [`std::thread::park`](../../std/thread/park-function.md) and [`std::thread::Thread`](../../std/thread/thread-struct/thread-struct.md)'s [`unpark`](../../std/thread/thread-struct/unpark.md) method and
[`Clone`](../clone/clone-trait/clone-trait-and-additional-implementors.md) implementation.

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L529).
