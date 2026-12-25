# `Simd`: `Debug` output

```rust
impl<T, const N: usize> Debug for Simd<T, N> where T: SimdElement + Debug {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Nightly-only: `portable_simd`.

A `Simd<T, N>` has a debug format like the one for `[T]`:

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd::Simd;
# #[cfg(not(feature = "as_crate"))] use core::simd::Simd;
let floats = Simd::<f32, 4>::splat(-1.0);
assert_eq!(format!("{:?}", [-1.0; 4]), format!("{:?}", floats));
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/fmt.rs#L4).
