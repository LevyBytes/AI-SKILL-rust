# LSX floating-point multiply and divide: `lsx_vfmul` and `lsx_vfdiv`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfmul`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfmul_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfmul_d(a: m128d, b: m128d) -> m128d;
```

## `lsx_vfdiv`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfdiv_s(a: m128, b: m128) -> m128;

#[target_feature(enable = "lsx")]
pub fn lsx_vfdiv_d(a: m128d, b: m128d) -> m128d;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L380).
