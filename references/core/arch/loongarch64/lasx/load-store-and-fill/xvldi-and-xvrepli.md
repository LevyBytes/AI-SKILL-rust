# LASX constant vectors: `lasx_xvldi` and `lasx_xvrepli`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvldi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvldi(const IMM: i32) -> m256i;
```

## `lasx_xvrepli`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvrepli_b(const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepli_h(const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepli_w(const IMM: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvrepli_d(const IMM: i32) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L634).
