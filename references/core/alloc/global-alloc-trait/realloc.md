# `GlobalAlloc`: `realloc`

```rust
unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, new_size: usize) -> *mut u8
```

Provided. Stable since 1.28.0.

Shrinks or grows a block of memory to the given `new_size` in bytes.
The block is described by the given `ptr` pointer and `layout`.

If this returns a non-null pointer, then ownership of the memory block
referenced by `ptr` has been transferred to this allocator.
Any access to the old `ptr` is Undefined Behavior, even if the
allocation remained in-place. The newly returned pointer is the only valid pointer
for accessing this memory now.

The new memory block is allocated with `layout`,
but with the `size` updated to `new_size` in bytes.
This new layout must be used when deallocating the new memory block with `dealloc`.
The range `0..min(layout.size(), new_size)` of the new memory block is
guaranteed to have the same values as the original block.

If this method returns null, then ownership of the memory
block has not been transferred to this allocator, and the
contents of the memory block are unaltered.

## Safety

The caller must ensure that:

* `ptr` is allocated via this allocator,

* `layout` is the same layout that was used
  to allocate that block of memory,

* `new_size` is greater than zero.

* `new_size`, when rounded up to the nearest multiple of `layout.align()`,
  does not overflow `isize` (i.e., the rounded value must be less than or
  equal to `isize::MAX`).

If these are not followed, the behavior is undefined.

(Extension subtraits might provide more specific bounds on
behavior, e.g., guarantee a sentinel address or a null pointer
in response to a zero-size allocation request.)

## Errors

Returns null if the new layout does not meet the size
and alignment constraints of the allocator, or if reallocation
otherwise fails.

Implementations are encouraged to return null on memory
exhaustion rather than panicking or aborting, but this is not
a strict requirement. (Specifically: it is *legal* to
implement this trait atop an underlying native allocation
library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to a
reallocation error are encouraged to call the [`handle_alloc_error`](../../../alloc/allocation/handle-alloc-error-function.md) function,
rather than directly invoking `panic!` or similar.

Source: [`global.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/global.rs#L331).
