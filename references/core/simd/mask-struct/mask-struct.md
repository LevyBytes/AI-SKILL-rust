# `std::simd::Mask` struct

`std::simd::Mask`, also `core::simd::Mask`.

```rust
#[repr(transparent)]
pub struct Mask<T, const N: usize>(/* private fields */)
where
    T: MaskElement,;
```

Nightly-only: `portable_simd`.

A SIMD vector mask for `N` elements of width specified by `Element`.

Masks represent boolean inclusion/exclusion on a per-element basis.

The layout of this type is unspecified, and may change between platforms
and/or Rust versions, and code should not assume that it is equivalent to
`[T; N]`.

`N` cannot be 0 and may be at most 64. This limit may be increased in
the future.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L128).
