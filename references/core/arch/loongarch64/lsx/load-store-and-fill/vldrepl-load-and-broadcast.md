# LSX load and broadcast: `lsx_vldrepl`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vldrepl`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vldrepl_b(mem_addr: *const i8, const IMM_S12: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vldrepl_h(mem_addr: *const i8, const IMM_S11: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vldrepl_w(mem_addr: *const i8, const IMM_S10: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vldrepl_d(mem_addr: *const i8, const IMM_S9: i32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3007).
