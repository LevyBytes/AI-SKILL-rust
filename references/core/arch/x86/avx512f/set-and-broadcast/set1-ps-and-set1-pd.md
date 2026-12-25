# AVX-512F: filling every lane with one float, `set1_ps` and `set1_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set1_ps`

```rust
/// Broadcast 32-bit float `a` to all elements of `dst`.
///
/// [Intel's documentation]( https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set1_ps&expand=4981)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set1_ps(a: f32) -> __m512;
```

## `set1_pd`

```rust
/// Broadcast 64-bit float `a` to all elements of `dst`.
///
/// [Intel's documentation]( https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set1_pd&expand=4975)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set1_pd(a: f64) -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L31138).
