# AVX-512F: repeating four listed floats with `set4_ps`, `setr4_ps`, `set4_pd` and `setr4_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set4_ps`

```rust
/// Set packed single-precision (32-bit) floating-point elements in dst with the repeated 4 element sequence.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set4_ps&expand=4985)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set4_ps(d: f32, c: f32, b: f32, a: f32) -> __m512;
```

## `setr4_ps`

```rust
/// Set packed single-precision (32-bit) floating-point elements in dst with the repeated 4 element sequence in reverse order.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setr4_ps&expand=5012)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setr4_ps(d: f32, c: f32, b: f32, a: f32) -> __m512;
```

## `set4_pd`

```rust
/// Set packed double-precision (64-bit) floating-point elements in dst with the repeated 4 element sequence.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_set4_pd&expand=4984)
#[target_feature(enable = "avx512f")]
pub fn _mm512_set4_pd(d: f64, c: f64, b: f64, a: f64) -> __m512d;
```

## `setr4_pd`

```rust
/// Set packed double-precision (64-bit) floating-point elements in dst with the repeated 4 element sequence in reverse order.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_setr4_pd&expand=5011)
#[target_feature(enable = "avx512f")]
pub fn _mm512_setr4_pd(d: f64, c: f64, b: f64, a: f64) -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L17004).
