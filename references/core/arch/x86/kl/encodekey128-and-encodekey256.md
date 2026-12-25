# Key Locker: wrapping an AES key into a handle with `_mm_encodekey128_u32` and `_mm_encodekey256_u32`

Key Locker intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `encodekey128_u32`

```rust
/// Wrap a 128-bit AES key into a 384-bit key handle and stores it in `handle`. Returns the `control`
/// parameter used to create the IWKey.
///
///  - `key_params[0]`: If set, this key can only be used by the Kernel.
///  - `key_params[1]`: If set, this key can not be used to encrypt.
///  - `key_params[2]`: If set, this key can not be used to decrypt.
///  - `key_params[31:3]`: Reserved for future use, must be set to `0`.
///
/// Note that these restrictions need hardware support, and the supported restrictions can be found by
/// calling `__cpuid(0x19)` and checking the `EAX[0:2]` bits. Failing to follow these restrictions may
/// result in a General Protection Exception.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_encodekey128_u32)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_encodekey128_u32(key_params: u32, key: __m128i, handle: *mut u8) -> u32;
```

## `encodekey256_u32`

```rust
/// Wrap a 256-bit AES key into a 512-bit key handle and stores it in `handle`. Returns the `control`
/// parameter used to create the IWKey.
///
///  - `key_params[0]`: If set, this key can only be used by the Kernel.
///  - `key_params[1]`: If set, this key can not be used to encrypt.
///  - `key_params[2]`: If set, this key can not be used to decrypt.
///  - `key_params[31:3]`: Reserved for future use, must be set to `0`.
///
/// Note that these restrictions need hardware support, and the supported restrictions can be found by
/// calling `__cpuid(0x19)` and checking the `EAX[0:2]` bits. Failing to follow these restrictions may
/// result in a General Protection Exception.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_encodekey256_u32)
#[target_feature(enable = "kl")]
pub unsafe fn _mm_encodekey256_u32(
    key_params: u32,
    key_lo: __m128i,
    key_hi: __m128i,
    handle: *mut u8,
) -> u32;
```

Source: [`kl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/kl.rs#L158).
