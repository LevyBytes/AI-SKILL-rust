# LSX permute of words: `lsx_vpermi_w`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vpermi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vpermi_w(a: m128i, b: m128i, const IMM8: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3552).
