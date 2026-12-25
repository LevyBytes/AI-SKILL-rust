# `*mut T`: `write_bytes`

```rust
pub const unsafe fn write_bytes(self, val: u8, count: usize)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.83.0.

Invokes memset on the specified pointer, setting `count * size_of::<T>()`
bytes of memory starting at `self` to `val`.

See [`ptr::write_bytes`](../../../ptr/write-bytes-function.md) for safety concerns and examples.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1418).
