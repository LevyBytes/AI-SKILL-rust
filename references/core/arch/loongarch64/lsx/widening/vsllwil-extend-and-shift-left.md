# LSX extension with a shift left: `lsx_vsllwil`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsllwil`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_h_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_w_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_d_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_hu_bu(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_wu_hu(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsllwil_du_wu(a: m128i, const IMM5: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1643).
