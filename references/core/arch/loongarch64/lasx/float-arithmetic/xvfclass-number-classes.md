# LASX floating-point classification: `lasx_xvfclass`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfclass`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfclass_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfclass_d(a: m256d) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1519).
