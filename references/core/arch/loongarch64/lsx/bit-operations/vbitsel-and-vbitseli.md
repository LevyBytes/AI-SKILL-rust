# LSX bit select: `lsx_vbitsel_v` and `lsx_vbitseli_b`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vbitsel`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitsel_v(a: m128i, b: m128i, c: m128i) -> m128i;
```

## `lsx_vbitseli`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbitseli_b(a: m128i, b: m128i, const IMM8: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1346).
