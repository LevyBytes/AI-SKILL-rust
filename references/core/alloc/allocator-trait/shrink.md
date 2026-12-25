# `Allocator`: `shrink`

```rust
unsafe fn shrink(
    &self,
    ptr: NonNull<u8>,
    old_layout: Layout,
    new_layout: Layout,
) -> Result<NonNull<[u8]>, AllocError>
```

Provided. Stable since 1.100.0; const is nightly-only: `const_heap`.

Attempts to shrink the memory block.

Returns a new [`NonNull<[u8]>`](../../ptr/non-null-struct/non-null-struct.md) containing a pointer and the actual size of the allocated
memory. The pointer is suitable for holding data described by `new_layout`. To accomplish
this, the allocator may shrink the allocation referenced by `ptr` to fit the new layout.

If this returns `Ok`, then the memory block referenced by `ptr` has been [*invalidated*](allocated-invalidated-and-fitting-blocks.md#invalidating-memory-blocks).
The old `ptr` must not be used to access the memory, even if the allocation was shrunk in-place.
The newly returned pointer is the only valid pointer for accessing this memory now.
All bytes past `new_layout.size()` should be assumed to be uninitialised.

If this method returns `Err`, then the memory block has not been *invalidated*,
and the contents of the memory block are unaltered.

## Safety

* `ptr` must denote a block of memory [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](allocated-invalidated-and-fitting-blocks.md#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be smaller than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

## Errors

Returns `Err` if the new layout does not meet the allocator's size and alignment
constraints of the allocator, or if shrinking otherwise fails.

Implementations are encouraged to return `Err` on memory exhaustion rather than
aborting, but this is not a strict requirement. (Specifically: it is *legal* to implement
this trait atop an underlying native allocation library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an allocation error are encouraged to
call the [`handle_alloc_error`](../../../alloc/allocation/handle-alloc-error-function.md) function, rather than directly invoking `panic!` or similar.

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L444).
