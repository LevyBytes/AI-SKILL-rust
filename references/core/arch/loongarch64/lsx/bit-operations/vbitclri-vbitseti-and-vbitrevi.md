# LSX single-bit clear, set and flip at a constant position: `lsx_vbitclri`, `lsx_vbitseti` and `lsx_vbitrevi`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vbitclri`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitclri_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclri_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclri_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitclri_d(a: m128i, const IMM6: u32) -> m128i;
```

## `lsx_vbitseti`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitseti_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitseti_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitseti_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitseti_d(a: m128i, const IMM6: u32) -> m128i;
```

## `lsx_vbitrevi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitrevi_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrevi_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrevi_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vbitrevi_d(a: m128i, const IMM6: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L962).
