# SSE: building a `__m128` from given floats with `_mm_set_ps`, `_mm_setr_ps` and `_mm_set_ss`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `set_ps`

````rust
/// Construct a `__m128` from four floating point values highest to lowest.
///
/// Note that `a` will be the highest 32 bits of the result, and `d` the
/// lowest. This matches the standard way of writing bit patterns on x86:
///
/// ```text
///  bit    127 .. 96  95 .. 64  63 .. 32  31 .. 0
///        +---------+---------+---------+---------+
///        |    a    |    b    |    c    |    d    |   result
///        +---------+---------+---------+---------+
/// ```
///
/// Alternatively:
///
/// ```text
/// let v = _mm_set_ps(d, c, b, a);
/// ```
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set_ps)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub fn _mm_set_ps(a: f32, b: f32, c: f32, d: f32) -> __m128;
````

## `setr_ps`

````rust
/// Construct a `__m128` from four floating point values lowest to highest.
///
/// This matches the memory order of `__m128`, i.e., `a` will be the lowest 32
/// bits of the result, and `d` the highest.
///
/// ```text
/// assert_eq!(__m128::new(a, b, c, d), _mm_setr_ps(a, b, c, d));
/// ```
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_setr_ps)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub fn _mm_setr_ps(a: f32, b: f32, c: f32, d: f32) -> __m128;
````

## `set_ss`

```rust
/// Construct a `__m128` with the lowest element set to `a` and the rest set to
/// zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set_ss)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub fn _mm_set_ss(a: f32) -> __m128;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L974).
