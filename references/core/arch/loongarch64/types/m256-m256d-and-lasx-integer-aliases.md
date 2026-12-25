# LASX floating-point vector types `m256` and `m256d`, with the aliases `v32i8` to `v4u64`

Vector and register types of `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `m256`

```rust
/// 256-bit wide set of eight `f32` values, LoongArch-specific
///
/// This type is the same as the `__m256` type defined in `lasxintrin.h`,
/// representing a 256-bit SIMD register which internally consists of
/// eight packed `f32` instances. Usage of this type typically occurs in
/// conjunction with the `lasx` target features for LoongArch.
///
/// Note that unlike `m256i`, the integer version of the 256-bit registers,
/// this `m256` type has *one* interpretation. Each instance of `m256`
/// always corresponds to `f32x8`, or eight `f32` values packed together.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding  between two consecutive elements); however, the
/// alignment is different and equal to the size of the type. Note that the
/// ABI for function calls may *not* be the same.
///
/// Most intrinsics using `m256` are prefixed with `lasx_` and are
/// suffixed with "s".
#[repr(simd)]
pub struct m256(/* private fields */);
// Implements Copy, Clone, Debug
```

## `m256d` and the aliases `v32i8` to `v4u64`

```rust
/// 256-bit wide set of four `f64` values, LoongArch-specific
///
/// This type is the same as the `__m256d` type defined in `lasxintrin.h`,
/// representing a 256-bit SIMD register which internally consists of
/// four packed `f64` instances. Usage of this type typically occurs in
/// conjunction with the `lasx` target features for LoongArch.
///
/// Note that unlike `m256i`, the integer version of the 256-bit registers,
/// this `m256d` type has *one* interpretation. Each instance of `m256d`
/// always corresponds to `f64x4`, or four `f64` values packed together.
///
/// The in-memory representation of this type is the same as the one of an
/// equivalent array (i.e. the in-memory order of elements is the same, and
/// there is no padding); however, the alignment is different and equal to
/// the size of the type. Note that the ABI for function calls may *not* be
/// the same.
///
/// Most intrinsics using `m256d` are prefixed with `lasx_` and are suffixed
/// with "d". Not to be confused with "d" which is used for `m256i`.
#[repr(simd)]
pub struct m256d(/* private fields */);
// Implements Copy, Clone, Debug

pub type v32i8 = m256i;

pub type v16i16 = m256i;

pub type v8i32 = m256i;

pub type v4i64 = m256i;

pub type v32u8 = m256i;

pub type v16u16 = m256i;

pub type v8u32 = m256i;

pub type v4u64 = m256i;
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/types.rs).
