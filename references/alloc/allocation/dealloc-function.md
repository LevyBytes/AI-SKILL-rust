# `std::alloc::dealloc` function

```rust
pub unsafe fn dealloc(ptr: *mut u8, layout: Layout)
```

`std::alloc::dealloc`, also `alloc::alloc::dealloc`. Stable since 1.28.0.

Deallocates memory with the global allocator.

This function forwards calls to the [`GlobalAlloc::dealloc`](../../core/alloc/global-alloc-trait/dealloc.md) method
of the allocator registered with the `#[global_allocator]` attribute
if there is one, or the `std` crate’s default.

Note, however, that invoking this function is *not* equivalent to invoking the underlying
[`GlobalAlloc::dealloc`](../../core/alloc/global-alloc-trait/dealloc.md) method of the registered allocator directly. Users of this function
cannot assume anything about what the allocator does, other than the documented requirements.
This means:

- This function may non-deterministically entirely skip the underlying allocator, e.g. if the
  compiler can show that this allocation can be replaced by a stack variable. The compiler may
  also merge multiple allocation operations into one, as long as it can also adjust all
  corresponding deallocation operations accordingly.
- The pointer passed to this function must have been obtained by invoking [`alloc`](alloc-function.md),
  [`alloc_zeroed`](alloc-zeroed-function.md), or [`realloc`](realloc-function.md). In particular, passing a pointer returned by the underlying
  methods on [`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md) is not permitted.
- This function de-initializes the contents of the allocation before handing it to the allocator.
  So even if you know that the program previously initialized that memory, the allocator cannot
  rely on it being initialized.

Users of this function have to consider that in the future, allocators may be allowed to unwind.

This function is expected to be deprecated in favor of the `deallocate` method
of the [`Global`](global-allocator-wrapper.md) type when it and the [`Allocator`](../../core/alloc/allocator-trait/allocator-trait.md) trait become stable.

## Safety

See [`GlobalAlloc::dealloc`](../../core/alloc/global-alloc-trait/dealloc.md).

Source: [`alloc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/alloc.rs#L195).
