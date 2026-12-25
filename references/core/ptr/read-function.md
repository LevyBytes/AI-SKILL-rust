# `std::ptr::read` function

```rust
pub const unsafe fn read<T>(src: *const T) -> T
```

`std::ptr::read`, also `core::ptr::read`. Stable since 1.0.0; const since 1.71.0.

Reads the value from `src` without moving it. This leaves the
memory in `src` unchanged.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `src` must be [valid](ptr-module-validity-and-alignment.md#safety) for reads or `T` must be a ZST.

* `src` must be properly aligned. Use [`read_unaligned`](read-unaligned-function.md) if this is not the
  case.

* `src` must point to a properly initialized value of type `T`.

Note that even if `T` has size `0`, the pointer must be properly aligned.

Care must be taken around [ownership of the returned value](read-ownership-and-examples.md#ownership-of-the-returned-value).

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L1719).
