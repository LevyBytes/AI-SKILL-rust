# `Simd`: lexicographic `Ord` and `PartialOrd`

## `Ord` for `Simd<T, N>`

```rust
impl<T, const N: usize> Ord for Simd<T, N> where T: SimdElement + Ord
```

Nightly-only: `portable_simd`.

Lexicographic order. For the SIMD elementwise minimum and maximum, use simd_min and simd_max instead.

## `PartialOrd` for `Simd<T, N>`

```rust
impl<T, const N: usize> PartialOrd for Simd<T, N> where T: SimdElement + PartialOrd
```

Nightly-only: `portable_simd`.

Lexicographic order. For the SIMD elementwise minimum and maximum, use simd_min and simd_max instead.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L950).
