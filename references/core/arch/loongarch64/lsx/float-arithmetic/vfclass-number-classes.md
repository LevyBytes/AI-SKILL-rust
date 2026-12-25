# LSX floating-point classification: `lsx_vfclass`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfclass`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfclass_s(a: m128) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfclass_d(a: m128d) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1460).
