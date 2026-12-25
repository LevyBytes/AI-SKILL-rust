# `Allocator`: `grow` and `grow_zeroed`

## `grow`

```rust
unsafe fn grow(
    &self,
    ptr: NonNull<u8>,
    old_layout: Layout,
    new_layout: Layout,
) -> Result<NonNull<[u8]>, AllocError>
```

Provided. Stable since 1.100.0; const is nightly-only: `const_heap`.

Attempts to extend the memory block.

Returns a new [`NonNull<[u8]>`](../../ptr/non-null-struct/non-null-struct.md) containing a pointer and the actual size of the allocated
memory. The pointer is suitable for holding data described by `new_layout`. To accomplish
this, the allocator may extend the allocation referenced by `ptr` to fit the new layout.

If this returns `Ok`, then the memory block referenced by `ptr` has been [*invalidated*](allocated-invalidated-and-fitting-blocks.md#invalidating-memory-blocks).
The old `ptr` must not be used to access the memory, even if the allocation was grown in-place.
The newly returned pointer is the only valid pointer for accessing this memory now.
All bytes past `old_layout.size()` should be assumed to be uninitialised.

If this method returns `Err`, then the memory block has not been *invalidated*,
and the contents of the memory block are unaltered.

### Safety

* `ptr` must denote a block of memory [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](allocated-invalidated-and-fitting-blocks.md#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be greater than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

### Errors

Returns `Err` if the new layout does not meet the allocator's size and alignment
constraints of the allocator, or if growing otherwise fails.

[Memory exhaustion should return `Err` rather than abort](shrink.md#errors).

[Aborting on an allocation error with `handle_alloc_error`](shrink.md#errors).

## `grow_zeroed`

```rust
unsafe fn grow_zeroed(
    &self,
    ptr: NonNull<u8>,
    old_layout: Layout,
    new_layout: Layout,
) -> Result<NonNull<[u8]>, AllocError>
```

Provided. Stable since 1.100.0; const is nightly-only: `const_heap`.

Behaves like `grow`, but also ensures that the new contents are set to zero before being
returned.

The memory block will contain the following contents after a successful call to
`grow_zeroed`:

  * Bytes `0..old_layout.size()` are preserved from the original allocation.
  * Bytes `old_layout.size()..new_size` are zeroed. `new_size` refers to the size
    of the memory block returned by the `grow_zeroed` call, which may be larger than
    `new_layout.size()`.

### Safety

* `ptr` must denote a block of memory [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) via this allocator.
* `old_layout` must [*fit*](allocated-invalidated-and-fitting-blocks.md#memory-fitting) that block of memory (The `new_layout` argument need not fit it.).
* `new_layout.size()` must be greater than or equal to `old_layout.size()`.

Note that `new_layout.align()` need not be the same as `old_layout.align()`.

### Errors

Returns `Err` if the new layout does not meet the allocator's size and alignment
constraints of the allocator, or if growing otherwise fails.

[Memory exhaustion should return `Err` rather than abort](shrink.md#errors).

[Aborting on an allocation error with `handle_alloc_error`](shrink.md#errors).

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L316).
