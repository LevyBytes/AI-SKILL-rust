# `__m128bh`, `__m256bh` and `__m512bh` for BF16, and `__m128h` for eight `f16` values

Vector and register types of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `__m128bh` and `__m256bh`

```rust
/// 128-bit wide set of eight `u16` types, x86-specific
///
/// This type is representing a 128-bit SIMD register which internally is consisted of
/// eight packed `u16` instances. Its purpose is for bf16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
#[repr(simd)]
pub struct __m128bh(/* private fields */);
// Implements Copy, Clone, Debug

/// 256-bit wide set of 16 `u16` types, x86-specific
///
/// This type is the same as the `__m256bh` type defined by Intel,
/// representing a 256-bit SIMD register which internally is consisted of
/// 16 packed `u16` instances. Its purpose is for bf16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
#[repr(simd)]
pub struct __m256bh(/* private fields */);
// Implements Copy, Clone, Debug
```

## `__m512bh` and `__m128h`

```rust
/// 512-bit wide set of 32 `u16` types, x86-specific
///
/// This type is the same as the `__m512bh` type defined by Intel,
/// representing a 512-bit SIMD register which internally is consisted of
/// 32 packed `u16` instances. Its purpose is for bf16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
#[repr(simd)]
pub struct __m512bh(/* private fields */);
// Implements Copy, Clone, Debug

/// 128-bit wide set of 8 `f16` types, x86-specific
///
/// This type is the same as the `__m128h` type defined by Intel,
/// representing a 128-bit SIMD register which internally is consisted of
/// 8 packed `f16` instances. its purpose is for f16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
// Stable since 1.94.0
#[repr(simd)]
pub struct __m128h(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`x86`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/mod.rs#L364).
