# LSX saturation with an immediate: `lsx_vsat`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsat`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsat_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_d(a: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_bu(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_hu(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_wu(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsat_du(a: m128i, const IMM6: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1106).
