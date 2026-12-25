# s390x floating-point class test: `vec_fp_test_data_class` and the `__VEC_CLASS_FP_*` constants

## `vec_fp_test_data_class`

```rust
/// Vector Floating-Point Test Data Class
///
/// You can use the `__VEC_CLASS_FP_*` constants as the argument for this operand
#[target_feature(enable = "vector")]
pub unsafe fn vec_fp_test_data_class<T: VectorFpTestDataClass, const CLASS: u32>(
    a: T,
    c: *mut i32,
) -> T::Result;
```

Vector facility intrinsics, `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

## `__VEC_CLASS_FP_*` constants

```rust
pub const __VEC_CLASS_FP_ZERO_P: u32 = 2_048u32;

pub const __VEC_CLASS_FP_ZERO_N: u32 = 1_024u32;

pub const __VEC_CLASS_FP_ZERO: u32 = 3_072u32;

pub const __VEC_CLASS_FP_NORMAL_P: u32 = 512u32;

pub const __VEC_CLASS_FP_NORMAL_N: u32 = 256u32;

pub const __VEC_CLASS_FP_NORMAL: u32 = 768u32;

pub const __VEC_CLASS_FP_SUBNORMAL_P: u32 = 128u32;

pub const __VEC_CLASS_FP_SUBNORMAL_N: u32 = 64u32;

pub const __VEC_CLASS_FP_SUBNORMAL: u32 = 192u32;

pub const __VEC_CLASS_FP_INFINITY_P: u32 = 32u32;

pub const __VEC_CLASS_FP_INFINITY_N: u32 = 16u32;

pub const __VEC_CLASS_FP_INFINITY: u32 = 48u32;

pub const __VEC_CLASS_FP_QNAN_P: u32 = 8u32;

pub const __VEC_CLASS_FP_QNAN_N: u32 = 4u32;

pub const __VEC_CLASS_FP_QNAN: u32 = 12u32;

pub const __VEC_CLASS_FP_SNAN_P: u32 = 2u32;

pub const __VEC_CLASS_FP_SNAN_N: u32 = 1u32;

pub const __VEC_CLASS_FP_SNAN: u32 = 3u32;

pub const __VEC_CLASS_FP_NAN: u32 = 15u32;

pub const __VEC_CLASS_FP_NOT_NORMAL: u32 = 3_327u32;
```

Constants of `std::arch::s390x`. Nightly-only: `stdarch_s390x`.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/s390x/vector.rs#L5321).
