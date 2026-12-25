# SSE4a: extracting a bit field with `_mm_extract_si64` and `_mm_extracti_si64`

SSE4a intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `extract_si64`

```rust
/// Extracts the bit range specified by `y` from the lower 64 bits of `x`.
///
/// The `[13:8]` bits of `y` specify the index of the bit-range to extract. The
/// `[5:0]` bits of `y` specify the length of the bit-range to extract. All
/// other bits are ignored.
///
/// If the length is zero, it is interpreted as `64`. If the length and index
/// are zero, the lower 64 bits of `x` are extracted.
///
/// If `length == 0 && index > 0` or `length + index > 64` the result is
/// undefined.
///
/// The extracted bits are saved in the least-significant bit positions of the lower
/// quadword of the destination; the remaining bits in the lower quadword of the
/// destination register are cleared to 0. The upper quadword of the destination
/// register is undefined.
#[target_feature(enable = "sse4a")]
pub fn _mm_extract_si64(x: __m128i, y: __m128i) -> __m128i;
```

## `extracti_si64`

```rust
/// Extracts the specified bits from the lower 64 bits of the 128-bit integer vector operand at the
/// index `idx` and of the length `len`.
///
/// `idx` specifies the index of the LSB. `len` specifies the number of bits to extract. If length
/// and index are both zero, bits `[63:0]` of parameter `x` are extracted. It is a compile-time error
/// for `len + idx` to be greater than 64 or for `len` to be zero and `idx` to be non-zero.
///
/// The extracted bits are saved in the least-significant bit positions of the lower
/// quadword of the destination; the remaining bits in the lower quadword of the
/// destination register are cleared to 0. The upper quadword of the destination
/// register is undefined.
// Stable since 1.82.0
#[target_feature(enable = "sse4a")]
pub fn _mm_extracti_si64(x: __m128i, const LEN: i32, const IDX: i32) -> __m128i;
```

Source: [`sse4a.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse4a.rs#L40).
