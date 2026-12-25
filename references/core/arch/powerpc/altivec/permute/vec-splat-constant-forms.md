# AltiVec constant vectors: `vec_splat_s8`, `vec_splat_u8` and the 16-bit and 32-bit forms

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_splat_u8`

```rust
/// Vector Splat to Unsigned Byte
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_u8<const IMM5: i8>() -> vector_unsigned_char;
```

## `vec_splat_s8`

```rust
/// Vector Splat to Signed Byte
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_s8<const IMM5: i8>() -> vector_signed_char;
```

## `vec_splat_u16`

```rust
/// Vector Splat to Unsigned Halfword
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_u16<const IMM5: i8>() -> vector_unsigned_short;
```

## `vec_splat_s16`

```rust
/// Vector Splat to Signed Halfword
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_s16<const IMM5: i8>() -> vector_signed_short;
```

## `vec_splat_u32`

```rust
/// Vector Splat to Unsigned Word
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_u32<const IMM5: i8>() -> vector_unsigned_int;
```

## `vec_splat_s32`

```rust
/// Vector Splat to Signed Word
#[target_feature(enable = "altivec")]
pub unsafe fn vec_splat_s32<const IMM5: i8>() -> vector_signed_int;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4019).
