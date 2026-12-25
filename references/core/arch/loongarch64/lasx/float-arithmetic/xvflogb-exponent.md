# LASX exponent of floating-point lanes: `lasx_xvflogb`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvflogb`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvflogb_s(a: m256) -> m256;

#[target_feature(enable = "lasx")]
pub fn lasx_xvflogb_d(a: m256d) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1575).
