# NVPTX packed negate: `f16x2_neg`

NVPTX packed half-precision intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `f16x2_neg`

```rust
/// Arithmetic negate
///
/// <https://docs.nvidia.com/cuda/parallel-thread-execution/#half-precision-floating-point-instructions-neg>
///
/// Corresponds to the CUDA C intrinsic [`__hmin2`](https://docs.nvidia.com/cuda/cuda-math-api/group__CUDA__MATH____HALF2__COMPARISON.html#group__CUDA__MATH____HALF2__COMPARISON_1g9e17a33f96061804166f3fbd395422b6)
pub unsafe fn f16x2_neg(a: f16x2) -> f16x2;
```

Source: [`packed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/packed.rs#L89).
