# LSX rounding arithmetic shift right: `lsx_vsrar` and `lsx_vsrari`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsrar`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrar_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrar_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrar_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrar_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsrari`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrari_b(a: m128i, const IMM3: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrari_h(a: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrari_w(a: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrari_d(a: m128i, const IMM6: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L833).
