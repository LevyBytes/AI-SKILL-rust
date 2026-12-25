# LASX load and broadcast: `lasx_xvldrepl`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvldrepl`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvldrepl_b(mem_addr: *const i8, const IMM_S12: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvldrepl_h(mem_addr: *const i8, const IMM_S11: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvldrepl_w(mem_addr: *const i8, const IMM_S10: i32) -> m256i;

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvldrepl_d(mem_addr: *const i8, const IMM_S9: i32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2552).
