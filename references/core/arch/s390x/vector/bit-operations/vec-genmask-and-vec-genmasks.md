# s390x mask constants: `vec_genmask` and `vec_genmasks_8`, `_16`, `_32` and `_64`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_genmask`

```rust
/// Vector Generate Byte Mask
///
/// Generates byte masks for elements in the return vector. For each bit in a, if the bit is one, all bit positions
/// in the corresponding byte element of d are set to ones. Otherwise, if the bit is zero, the corresponding byte element is set to zero.
#[target_feature(enable = "vector")]
pub unsafe fn vec_genmask<const MASK: u16>() -> vector_unsigned_char;
```

## `vec_genmasks_8`

```rust
/// Vector Generate Mask (Byte)
#[target_feature(enable = "vector")]
pub unsafe fn vec_genmasks_8<const L: u8, const H: u8>() -> vector_unsigned_char;
```

## `vec_genmasks_16`

```rust
/// Vector Generate Mask (Halfword)
#[target_feature(enable = "vector")]
pub unsafe fn vec_genmasks_16<const L: u8, const H: u8>() -> vector_unsigned_short;
```

## `vec_genmasks_32`

```rust
/// Vector Generate Mask (Word)
#[target_feature(enable = "vector")]
pub unsafe fn vec_genmasks_32<const L: u8, const H: u8>() -> vector_unsigned_int;
```

## `vec_genmasks_64`

```rust
/// Vector Generate Mask (Doubleword)
#[target_feature(enable = "vector")]
pub unsafe fn vec_genmasks_64<const L: u8, const H: u8>() -> vector_unsigned_long_long;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L4679).
