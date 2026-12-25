# AArch64 MTE `__arm_mte_ptrdiff`: distance of tagged pointers

Memory tagging intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_mte`.

## `__arm_mte_ptrdiff`

```rust
/// Calculate the difference between the address parts of two pointers, ignoring
/// the tags, and sign-extending the result.
#[target_feature(enable = "mte")]
pub unsafe fn __arm_mte_ptrdiff<T, U>(a: *const T, b: *const U) -> i64;
```

Source: [`mte.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/mte.rs#L103).
