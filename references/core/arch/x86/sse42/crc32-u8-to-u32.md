# SSE4.2: CRC32-C with `_mm_crc32_u8`, `_mm_crc32_u16` and `_mm_crc32_u32`

SSE4.2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `crc32_u8`

```rust
/// Starting with the initial value in `crc`, return the accumulated
/// CRC32-C value for unsigned 8-bit integer `v`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_crc32_u8)
#[target_feature(enable = "sse4.2")]
pub fn _mm_crc32_u8(crc: u32, v: u8) -> u32;
```

## `crc32_u16`

```rust
/// Starting with the initial value in `crc`, return the accumulated
/// CRC32-C value for unsigned 16-bit integer `v`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_crc32_u16)
#[target_feature(enable = "sse4.2")]
pub fn _mm_crc32_u16(crc: u32, v: u16) -> u32;
```

## `crc32_u32`

```rust
/// Starting with the initial value in `crc`, return the accumulated
/// CRC32-C value for unsigned 32-bit integer `v`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_crc32_u32)
#[target_feature(enable = "sse4.2")]
pub fn _mm_crc32_u32(crc: u32, v: u32) -> u32;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L530).
