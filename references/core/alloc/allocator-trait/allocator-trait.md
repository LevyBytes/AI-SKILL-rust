# `std::alloc::Allocator` trait and its safety contract

## `std::alloc::Allocator` trait

```rust
pub unsafe trait Allocator
```

`std::alloc::Allocator`, also `core::alloc::Allocator`.

Stable since 1.100.0; const is nightly-only: `const_heap`.

An implementation of `Allocator` can allocate, grow, shrink, and deallocate arbitrary blocks of
data described via [`Layout`](../layout-struct/layout-struct.md).

`Allocator` is mostly designed to be implemented on ZSTs, references, or smart pointers,
but can also be implemented directly on the underlying memory-owning type so long as it
upholds the necessary guarantees. In general, an allocator of the type `MyAlloc([u8; N])`
cannot be soundly created without being pinned or otherwise immovable in order to be
correct.

In contrast to [`GlobalAlloc`](../global-alloc-trait/global-alloc-trait.md), `Allocator` allows zero-sized allocations. If an underlying
allocator does not support this (like jemalloc) or responds by returning a null pointer
(such as `libc::malloc`), this must be caught by the implementation.

In order to be usable in a flexible manner while still being sound, implementors of the trait
must uphold very detailed semantics as explained below; the following terms are thus provided
as vocabulary for allocator safety and implementation requirements:

## Safety

Implementors of `Allocator` must ensure that a memory block that
is [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) by the allocator points to valid memory
until that memory block is [*invalidated*](allocated-invalidated-and-fitting-blocks.md#invalidating-memory-blocks). The implementor must also
not violate this invariant of `Allocator` via allocator equivalences
that are in the implementor's control.

Additionally, any memory block returned by the allocator must
satisfy the allocation invariants described in `core::ptr`.
In particular, if a block has base address `p` and size `n`,
then `p as usize + n <= usize::MAX` must hold. These blocks must also
be wholly disjoint.

This ensures that pointer arithmetic within the allocation
(for example, `ptr.add(len)`) cannot overflow the address space, and
that it is possible to perform nonoverlapping copies between allocations.

None of the allocating or deallocating methods may unwind. This restriction
may be lifted in the future by ensuring unwinding out of an allocating function always
aborts. If an implementor of `Allocator` also has drop glue or directly implements `Drop`,
dropping the allocator must not result in an unwind.

It is undefined behavior for the allocator to read, write, or deallocate any memory that
is currently allocated. This memory is owned by the user; the allocator must not touch it.

Lastly, the methods on this trait must be *correct*; in particular, the layout requested
must be respected, calls must zero out memory if the documentation so requires,
returning an `AllocError` from a reallocating method must indeed ensure that
the old pointer was not invalidated, and de/reallocating calls must accept layouts
in the ranges defined by their documentation.

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L198).
