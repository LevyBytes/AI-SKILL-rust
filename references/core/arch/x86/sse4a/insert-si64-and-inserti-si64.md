# SSE4a: inserting a bit field with `_mm_insert_si64` and `_mm_inserti_si64`

SSE4a intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `insert_si64`

```rust
/// Inserts the `[length:0]` bits of `y` into `x` at `index`.
///
/// The bits of `y`:
///
/// - `[69:64]` specify the `length`,
/// - `[77:72]` specify the index.
///
/// If the `length` is zero it is interpreted as `64`. If `index + length > 64`
/// or `index > 0 && length == 0` the result is undefined.
///
/// The upper 64 bits of the destination are undefined.
#[target_feature(enable = "sse4a")]
pub fn _mm_insert_si64(x: __m128i, y: __m128i) -> __m128i;
```

## `inserti_si64`

```rust
/// Inserts the `len` least-significant bits from the lower 64 bits of the 128-bit integer vector operand `y` into
/// the lower 64 bits of the 128-bit integer vector operand `x` at the index `idx` and of the length `len`.
///
/// `idx` specifies the index of the LSB. `len` specifies the number of bits to insert. If length and index
/// are both zero, bits `[63:0]` of parameter `x` are replaced with bits `[63:0]` of parameter `y`. It is a
/// compile-time error for `len + idx` to be greater than 64 or for `len` to be zero and `idx` to be non-zero.
///
/// The upper 64 bits of the destination are undefined.
// Stable since 1.82.0
#[target_feature(enable = "sse4a")]
pub fn _mm_inserti_si64(x: __m128i, y: __m128i, const LEN: i32, const IDX: i32) -> __m128i;
```

Source: [`sse4a.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse4a.rs#L83).
