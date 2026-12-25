# LASX sign and zero extension: `lasx_xvexth` and `lasx_xvextl`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvexth`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_h_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_w_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_d_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_q_d(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_hu_bu(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_wu_hu(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_du_wu(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvexth_qu_du(a: m256i) -> m256i;
```

## `lasx_xvextl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvextl_qu_du(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvextl_q_d(a: m256i) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L3403).
