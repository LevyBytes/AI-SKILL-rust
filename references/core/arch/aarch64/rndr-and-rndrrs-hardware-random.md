# AArch64 `__rndr` and `__rndrrs`: hardware random numbers

Random number intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_rand`.

## `__rndr`

```rust
/// Stores a 64-bit random number into the object pointed to by the argument and returns
/// zero. If the implementation could not generate a random number within a reasonable
/// period of time the object pointed to by the input is set to zero and a non-zero value
/// is returned.
#[target_feature(enable = "rand")]
pub unsafe fn __rndr(value: *mut u64) -> i32;
```

## `__rndrrs`

```rust
/// Reseeds the random number generator. After that stores a 64-bit random number into
/// the object pointed to by the argument and returns zero. If the implementation could
/// not generate a random number within a reasonable period of time the object pointed
/// to by the input is set to zero and a non-zero value is returned.
#[target_feature(enable = "rand")]
pub unsafe fn __rndrrs(value: *mut u64) -> i32;
```

Source: [`rand.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/rand.rs#L30).
