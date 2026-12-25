# `alloc::intrinsics` module: `write_box_via_move`

## `intrinsics` module

Module `std::intrinsics`, also `alloc::intrinsics`. Nightly-only: `liballoc_internals`.

Intrinsics that cannot be moved to `core` because they depend on `alloc` types.

## `write_box_via_move`

```rust
pub fn write_box_via_move<T>(b: Box<MaybeUninit<T>>, x: T) -> Box<MaybeUninit<T>>
```

`alloc::intrinsics::write_box_via_move`. Nightly-only: `liballoc_internals`.

Writes `x` into `b`.

This is needed for `vec!`, which can't afford any extra copies of the argument (or else debug
builds regress), has to be written fully as a call chain without `let` (or else this breaks inference
of e.g. unsizing coercions), and can't use an `unsafe` block as that would then also
include the user-provided `$x`.

Source: [`intrinsics.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/intrinsics.rs).
