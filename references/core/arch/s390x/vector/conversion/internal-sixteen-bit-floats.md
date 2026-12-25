# s390x 16-bit float formats: `vec_extend_to_fp32_hi`, `vec_extend_to_fp32_lo`, `vec_round_from_fp32`, `vec_convert_to_fp16` and `vec_convert_from_fp16`

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `vec_extend_to_fp32_hi`

```rust
/// Converts the left-most half of `a` to a vector of single-precision numbers.
/// The format of the source vector elements is specified by `B`.
#[target_feature(enable = "nnp-assist")]
pub unsafe fn vec_extend_to_fp32_hi<const B: i32>(a: vector_signed_short) -> vector_float;
```

## `vec_extend_to_fp32_lo`

```rust
/// Converts the right-most half of `a` to a vector of single-precision numbers.
/// The format of the source vector elements is specified by `B`.
#[target_feature(enable = "nnp-assist")]
pub unsafe fn vec_extend_to_fp32_lo<const B: i32>(a: vector_signed_short) -> vector_float;
```

## `vec_round_from_fp32`

```rust
/// Converts the elements of single-precision vectors `a` and `b` to an internal floating point
/// format with 16-bit sized elements. The format of the target vector elements is specified by `C`.
#[target_feature(enable = "nnp-assist")]
pub unsafe fn vec_round_from_fp32<const C: i32>(
    a: vector_float,
    b: vector_float,
) -> vector_signed_short;
```

## `vec_convert_to_fp16`

```rust
/// Converts the elements of vector `a` to the 16-bit IEEE floating point format.
/// The format of the source vector elements is specified by `B`.
#[target_feature(enable = "nnp-assist")]
pub unsafe fn vec_convert_to_fp16<const B: i32>(
    a: vector_signed_short,
) -> vector_signed_short;
```

## `vec_convert_from_fp16`

```rust
/// Converts the elements of vector `a` to an internal floating point format.
/// The format of the target vector elements is specified by `B`.
#[target_feature(enable = "nnp-assist")]
pub unsafe fn vec_convert_from_fp16<const B: i32>(
    a: vector_signed_short,
) -> vector_signed_short;
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5974).
