# LSX arithmetic shift right and narrow: `lsx_vsran` and `lsx_vsrani`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vsran`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsran_b_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsran_h_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsran_w_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsrani`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsrani_b_h(a: m128i, b: m128i, const IMM4: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrani_h_w(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrani_w_d(a: m128i, b: m128i, const IMM6: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vsrani_d_q(a: m128i, b: m128i, const IMM7: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1696).
