# `Mask`: `resize`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn resize<const M: usize>(self, value: bool) -> Mask<T, M>
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Resize a mask.

If `M` > `N`, extends the length of a mask, setting the new elements to `value`.
If `M` < `N`, truncates the mask to the first `M` elements.

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::mask32x4;
let x = mask32x4::from_array([false, true, true, false]);
assert_eq!(x.resize::<8>(true).to_array(), [false, true, true, false, true, true, true, true]);
assert_eq!(x.resize::<2>(true).to_array(), [false, true]);
```

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L642).
