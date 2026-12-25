# `Allocator`: `deallocate`

```rust
unsafe fn deallocate(&self, ptr: NonNull<u8>, layout: Layout)
```

Required. Stable since 1.100.0; const is nightly-only: `const_heap`.

Deallocates the memory referenced by `ptr`.

## Safety

* `ptr` must denote a block of memory [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) via this allocator, and
* `layout` must [*fit*](allocated-invalidated-and-fitting-blocks.md#memory-fitting) that block of memory.

Note that it is *immediate* language UB for a deallocation or reallocation to
invalidate any outstanding references, smart pointers, etc.; thus, notably, an
allocator that has been moved into its own [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) memory may
not have its backing memory be freed, even if the allocator is never used again
afterwards. This is due to the fact that such a deallocation would invalidate the
`&self` reference passed to this method.

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L274).
