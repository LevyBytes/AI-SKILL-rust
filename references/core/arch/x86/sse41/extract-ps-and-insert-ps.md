# SSE4.1: one float lane with `_mm_extract_ps` and `_mm_insert_ps`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extract_ps`

````rust
/// Extracts a single-precision (32-bit) floating-point element from `a`,
/// selected with `IMM8`. The returned `i32` stores the float's bit-pattern,
/// and may be converted back to a floating point number via casting.
///
/// # Example
/// ```rust
/// # #[cfg(target_arch = "x86")]
/// # use std::arch::x86::*;
/// # #[cfg(target_arch = "x86_64")]
/// # use std::arch::x86_64::*;
/// # fn main() {
/// #    if is_x86_feature_detected!("sse4.1") {
/// #       #[target_feature(enable = "sse4.1")]
/// #       #[allow(unused_unsafe)] // FIXME remove after stdarch bump in rustc
/// #       unsafe fn worker() { unsafe {
/// let mut float_store = vec![1.0, 1.0, 2.0, 3.0];
/// let simd_floats = _mm_set_ps(2.5, 5.0, 7.5, 10.0);
/// let x: i32 = _mm_extract_ps::<2>(simd_floats);
/// float_store.push(f32::from_bits(x as u32));
/// assert_eq!(float_store, vec![1.0, 1.0, 2.0, 3.0, 5.0]);
/// #       }}
/// #       unsafe { worker() }
/// #   }
/// # }
/// ```
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_extract_ps)
#[target_feature(enable = "sse4.1")]
pub fn _mm_extract_ps(a: __m128, const IMM8: i32) -> i32;
````

## `insert_ps`

```rust
/// Select a single value in `b` to store at some position in `a`,
/// Then zero elements according to `IMM8`.
///
/// `IMM8` specifies which bits from operand `b` will be copied, which bits in
/// the result they will be copied to, and which bits in the result will be
/// cleared. The following assignments are made:
///
/// * Bits `[7:6]` specify the bits to copy from operand `b`:
///     - `00`: Selects bits `[31:0]` from operand `b`.
///     - `01`: Selects bits `[63:32]` from operand `b`.
///     - `10`: Selects bits `[95:64]` from operand `b`.
///     - `11`: Selects bits `[127:96]` from operand `b`.
///
/// * Bits `[5:4]` specify the bits in the result to which the selected bits
///   from operand `b` are copied:
///     - `00`: Copies the selected bits from `b` to result bits `[31:0]`.
///     - `01`: Copies the selected bits from `b` to result bits `[63:32]`.
///     - `10`: Copies the selected bits from `b` to result bits `[95:64]`.
///     - `11`: Copies the selected bits from `b` to result bits `[127:96]`.
///
/// * Bits `[3:0]`: If any of these bits are set, the corresponding result
///   element is cleared.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_insert_ps)
// Stable since 1.27.0
#[target_feature(enable = "sse4.1")]
pub fn _mm_insert_ps(a: __m128, b: __m128, const IMM8: i32) -> __m128;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L217).
