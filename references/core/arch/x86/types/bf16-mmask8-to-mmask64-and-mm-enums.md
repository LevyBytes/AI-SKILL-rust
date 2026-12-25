# `bf16`, the masks `__mmask8` to `__mmask64`, and the aliases `_MM_CMPINT_ENUM`, `_MM_MANTISSA_NORM_ENUM`, `_MM_MANTISSA_SIGN_ENUM` and `_MM_PERM_ENUM`

Vector and register types of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `bf16`, `__mmask64`, `__mmask32` and 6 more

```rust
/// The BFloat16 type used in AVX-512 intrinsics.
// Nightly-only: `stdarch_x86_avx512_bf16`
#[repr(transparent)]
pub struct bf16(/* private fields */);
impl bf16 {
    /// Raw transmutation from `u16`
    pub const fn from_bits(bits: u16) -> bf16;
    /// Raw transmutation to `u16`
    pub const fn to_bits(self) -> u16;
}
// Implements Copy, Clone, Debug

/// The `__mmask64` type used in AVX-512 intrinsics, a 64-bit integer
pub type __mmask64 = u64;

/// The `__mmask32` type used in AVX-512 intrinsics, a 32-bit integer
pub type __mmask32 = u32;

/// The `__mmask16` type used in AVX-512 intrinsics, a 16-bit integer
pub type __mmask16 = u16;

/// The `__mmask8` type used in AVX-512 intrinsics, a 8-bit integer
pub type __mmask8 = u8;

/// The `_MM_CMPINT_ENUM` type used to specify comparison operations in AVX-512 intrinsics.
pub type _MM_CMPINT_ENUM = i32;

/// The `MM_MANTISSA_NORM_ENUM` type used to specify mantissa normalized operations in AVX-512 intrinsics.
pub type _MM_MANTISSA_NORM_ENUM = i32;

/// The `MM_MANTISSA_SIGN_ENUM` type used to specify mantissa signed operations in AVX-512 intrinsics.
pub type _MM_MANTISSA_SIGN_ENUM = i32;

/// The `MM_PERM_ENUM` type used to specify shuffle operations in AVX-512 intrinsics.
pub type _MM_PERM_ENUM = i32;
```

Source: [`x86`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/mod.rs#L460).
