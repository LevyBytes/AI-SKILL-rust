# `Layout`: `dangling_ptr`

```rust
#[must_use]
pub const fn dangling_ptr(&self) -> NonNull<u8>
```

`impl Layout`. Stable since 1.95.0; const since 1.95.0.

Creates a `NonNull` that is dangling, but well-aligned for this Layout.

[Not usable as a marker for "not yet initialized"](../../ptr/dangling-and-dangling-mut.md#dangling).

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L276).
