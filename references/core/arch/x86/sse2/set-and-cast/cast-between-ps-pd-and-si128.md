# SSE2: reinterpreting vectors with `_mm_castpd_ps`, `_mm_castpd_si128`, `_mm_castps_pd`, `_mm_castps_si128`, `_mm_castsi128_pd` and `_mm_castsi128_ps`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `castpd_ps`

```rust
/// Casts a 128-bit floating-point vector of `[2 x double]` into a 128-bit
/// floating-point vector of `[4 x float]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castpd_ps)
#[target_feature(enable = "sse2")]
pub fn _mm_castpd_ps(a: __m128d) -> __m128;
```

## `castpd_si128`

```rust
/// Casts a 128-bit floating-point vector of `[2 x double]` into a 128-bit
/// integer vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castpd_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_castpd_si128(a: __m128d) -> __m128i;
```

## `castps_pd`

```rust
/// Casts a 128-bit floating-point vector of `[4 x float]` into a 128-bit
/// floating-point vector of `[2 x double]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castps_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_castps_pd(a: __m128) -> __m128d;
```

## `castps_si128`

```rust
/// Casts a 128-bit floating-point vector of `[4 x float]` into a 128-bit
/// integer vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castps_si128)
#[target_feature(enable = "sse2")]
pub fn _mm_castps_si128(a: __m128) -> __m128i;
```

## `castsi128_pd`

```rust
/// Casts a 128-bit integer vector into a 128-bit floating-point vector
/// of `[2 x double]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castsi128_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_castsi128_pd(a: __m128i) -> __m128d;
```

## `castsi128_ps`

```rust
/// Casts a 128-bit integer vector into a 128-bit floating-point vector
/// of `[4 x float]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_castsi128_ps)
#[target_feature(enable = "sse2")]
pub fn _mm_castsi128_ps(a: __m128i) -> __m128;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L3069).
