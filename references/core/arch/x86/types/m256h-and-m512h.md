# `__m256h` and `__m512h`: 16 or 32 `f16` values

Vector and register types of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `__m256h` and `__m512h`

```rust
/// 256-bit wide set of 16 `f16` types, x86-specific
///
/// This type is the same as the `__m256h` type defined by Intel,
/// representing a 256-bit SIMD register which internally is consisted of
/// 16 packed `f16` instances. its purpose is for f16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
// Stable since 1.94.0
#[repr(simd)]
pub struct __m256h(/* private fields */);
// Implements Copy, Clone, Debug

/// 512-bit wide set of 32 `f16` types, x86-specific
///
/// This type is the same as the `__m512h` type defined by Intel,
/// representing a 512-bit SIMD register which internally is consisted of
/// 32 packed `f16` instances. its purpose is for f16 related intrinsic
/// implementations.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
// Stable since 1.94.0
#[repr(simd)]
pub struct __m512h(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`x86`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/mod.rs#L409).
