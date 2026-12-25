# `Simd`: `splat`

```rust
pub const fn splat(value: T) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`; const is nightly-only: `portable_simd`.

Constructs a new SIMD vector with all elements set to the given value.

## Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::u32x4;
let v = u32x4::splat(8);
assert_eq!(v.as_array(), &[8, 8, 8, 8]);
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L151).
