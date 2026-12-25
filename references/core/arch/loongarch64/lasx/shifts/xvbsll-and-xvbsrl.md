# LASX shifts by whole bytes: `lasx_xvbsll_v` and `lasx_xvbsrl_v`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvbsll`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbsll_v(a: m256i, const IMM: u32) -> m256i;
```

## `lasx_xvbsrl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvbsrl_v(a: m256i, const IMM: u32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L850).
