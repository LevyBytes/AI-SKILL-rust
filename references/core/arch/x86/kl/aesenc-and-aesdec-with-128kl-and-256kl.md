# Key Locker: one block with `_mm_aesenc128kl_u8`, `_mm_aesdec128kl_u8`, `_mm_aesenc256kl_u8` and `_mm_aesdec256kl_u8`

Key Locker intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `aesenc128kl_u8`

```rust
/// Encrypt 10 rounds of unsigned 8-bit integers in `input` using 128-bit AES key specified in the
/// 384-bit key handle `handle`. Store the resulting unsigned 8-bit integers into the corresponding
/// elements of `output`. Returns `0` if the operation was successful, and `1` if the operation failed
/// due to a handle violation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesenc128kl_u8)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_aesenc128kl_u8(
    output: *mut __m128i,
    input: __m128i,
    handle: *const u8,
) -> u8;
```

## `aesdec128kl_u8`

```rust
/// Decrypt 10 rounds of unsigned 8-bit integers in `input` using 128-bit AES key specified in the
/// 384-bit key handle `handle`. Store the resulting unsigned 8-bit integers into the corresponding
/// elements of `output`. Returns `0` if the operation was successful, and `1` if the operation failed
/// due to a handle violation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesdec128kl_u8)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_aesdec128kl_u8(
    output: *mut __m128i,
    input: __m128i,
    handle: *const u8,
) -> u8;
```

## `aesenc256kl_u8`

```rust
/// Encrypt 14 rounds of unsigned 8-bit integers in `input` using 256-bit AES key specified in the
/// 512-bit key handle `handle`. Store the resulting unsigned 8-bit integers into the corresponding
/// elements of `output`. Returns `0` if the operation was successful, and `1` if the operation failed
/// due to a handle violation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesenc256kl_u8)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_aesenc256kl_u8(
    output: *mut __m128i,
    input: __m128i,
    handle: *const u8,
) -> u8;
```

## `aesdec256kl_u8`

```rust
/// Decrypt 14 rounds of unsigned 8-bit integers in `input` using 256-bit AES key specified in the
/// 512-bit key handle `handle`. Store the resulting unsigned 8-bit integers into the corresponding
/// elements of `output`. Returns `0` if the operation was successful, and `1` if the operation failed
/// due to a handle violation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesdec256kl_u8)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_aesdec256kl_u8(
    output: *mut __m128i,
    input: __m128i,
    handle: *const u8,
) -> u8;
```

Source: [`kl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/kl.rs#L203).
