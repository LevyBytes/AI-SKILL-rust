# `GlobalAlloc`: `dealloc`

```rust
unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout)
```

Required. Stable since 1.28.0.

Deallocates the block of memory at the given `ptr` pointer with the given `layout`.

## Safety

The caller must ensure:

* `ptr` is a block of memory currently allocated via this allocator and,

* `layout` is the same layout that was used to allocate that block of
  memory.

Otherwise the behavior is undefined.

Source: [`global.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/global.rs#L238).
