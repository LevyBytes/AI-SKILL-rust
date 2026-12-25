# s390x broadcasts: `vec_splat`, `vec_splats` and the constant forms `vec_splat_s8` to `vec_splat_u64`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_splat`

```rust
/// Vector Splat
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat<T: VectorSplat, const IMM: u32>(a: T) -> T;
```

## `vec_splats`

```rust
/// Vector Splats
#[target_feature(enable = "vector")]
pub unsafe fn vec_splats<T: VectorSplats<U>, U>(a: T) -> U;
```

## `vec_splat_s8`

```rust
/// Vector Splat Signed Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_s8<const IMM: i8>() -> vector_signed_char;
```

## `vec_splat_s16`

```rust
/// Vector Splat Signed Halfword
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_s16<const IMM: i16>() -> vector_signed_short;
```

## `vec_splat_s32`

```rust
/// Vector Splat Signed Word
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_s32<const IMM: i16>() -> vector_signed_int;
```

## `vec_splat_s64`

```rust
/// Vector Splat Signed Doubleword
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_s64<const IMM: i16>() -> vector_signed_long_long;
```

## `vec_splat_u8`

```rust
/// Vector Splat Unsigned Byte
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_u8<const IMM: u8>() -> vector_unsigned_char;
```

## `vec_splat_u16`

```rust
/// Vector Splat Unsigned Halfword
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_u16<const IMM: i16>() -> vector_unsigned_short;
```

## `vec_splat_u32`

```rust
/// Vector Splat Unsigned Word
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_u32<const IMM: i16>() -> vector_unsigned_int;
```

## `vec_splat_u64`

```rust
/// Vector Splat Unsigned Doubleword
#[target_feature(enable = "vector")]
pub unsafe fn vec_splat_u64<const IMM: i16>() -> vector_unsigned_long_long;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4268).
