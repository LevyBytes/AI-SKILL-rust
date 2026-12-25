# SSE: shuffling floats with `_mm_shuffle_ps` and the control helper `_MM_SHUFFLE`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `shuffle_ps`

```rust
/// Shuffles packed single-precision (32-bit) floating-point elements in `a` and
/// `b` using `MASK`.
///
/// The lower half of result takes values from `a` and the higher half from
/// `b`. Mask is split to 2 control bits each to index the element from inputs.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shuffle_ps)
///
/// Note that there appears to be a mistake within Intel's Intrinsics Guide.
/// `_mm_shuffle_ps` is supposed to take an `i32` instead of a `u32`
/// as is the case for [other shuffle intrinsics](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shuffle_).
/// Performing an implicit type conversion between an unsigned integer and a signed integer
/// does not cause a problem in C, however Rust's commitment to strong typing does not allow this.
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "sse")]
pub fn _mm_shuffle_ps(a: __m128, b: __m128, const MASK: i32) -> __m128;
```

## `MM_SHUFFLE`

```rust
/// A utility function for creating masks to use with Intel shuffle and
/// permute intrinsics.
// Nightly-only: `stdarch_x86_mm_shuffle`
pub const fn _MM_SHUFFLE(z: u32, y: u32, x: u32, w: u32) -> i32;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1045).
