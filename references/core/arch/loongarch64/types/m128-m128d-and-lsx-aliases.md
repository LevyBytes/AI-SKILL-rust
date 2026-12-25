# LSX floating-point vector types `m128` and `m128d`, with the aliases `v16i8` to `v2f64`

Vector and register types of `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `m128`

```rust
/// 128-bit wide set of four `f32` values, LoongArch-specific
///
/// This type is the same as the `__m128` type defined in `lsxintrin.h`,
/// representing a 128-bit SIMD register which internally consists of
/// four packed `f32` instances. Usage of this type typically occurs in
/// conjunction with the `lsx` and higher target features for LoongArch.
///
/// Note that unlike `m128i`, the integer version of the 128-bit registers,
/// this `m128` type has *one* interpretation. Each instance of `m128`
/// corresponds to `f32x4`, or four `f32` values packed together.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
///
/// Most intrinsics using `m128` are prefixed with `lsx_` and are suffixed
/// with "s".
#[repr(simd)]
pub struct m128(/* private fields */);
// Implements Copy, Clone, Debug
```

## `m128d` and the aliases `v16i8` to `v2u64`

```rust
/// 128-bit wide set of two `f64` values, LoongArch-specific
///
/// This type is the same as the `__m128d` type defined in `lsxintrin.h`,
/// representing a 128-bit SIMD register which internally consists of
/// two packed `f64` instances. Usage of this type typically occurs in
/// conjunction with the `lsx` and higher target features for LoongArch.
///
/// Note that unlike `m128i`, the integer version of the 128-bit registers,
/// this `m128d` type has *one* interpretation. Each instance of `m128d`
/// always corresponds to `f64x2`, or two `f64` values packed together.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
///
/// Most intrinsics using `m128d` are prefixed with `lsx_` and are suffixed
/// with "d". Not to be confused with "d" which is used for `m128i`.
#[repr(simd)]
pub struct m128d(/* private fields */);
// Implements Copy, Clone, Debug

pub type v16i8 = m128i;

pub type v8i16 = m128i;

pub type v4i32 = m128i;

pub type v2i64 = m128i;

pub type v16u8 = m128i;

pub type v8u16 = m128i;

pub type v4u32 = m128i;

pub type v2u64 = m128i;
```

## `v4f32` and `v2f64`

```rust
pub type v4f32 = m128;

pub type v2f64 = m128d;
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/types.rs).
