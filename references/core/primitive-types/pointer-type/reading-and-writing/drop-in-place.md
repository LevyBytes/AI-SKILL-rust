# `*mut T`: `drop_in_place`

```rust
pub unsafe fn drop_in_place(self)
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const is nightly-only: `const_drop_in_place`.

Executes the destructor (if any) of the pointed-to value.

See [`ptr::drop_in_place`](../../../ptr/drop-in-place-function.md) for safety concerns and examples.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1381).
