# LASX interleave of low or high halves: `lasx_xvilvl` and `lasx_xvilvh`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvilvl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvilvl_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvl_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvl_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvl_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvilvh`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvilvh_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvh_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvh_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvilvh_d(a: m256i, b: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L790).
