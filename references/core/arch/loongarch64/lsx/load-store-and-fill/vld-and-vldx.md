# LSX load: `lsx_vld` and `lsx_vldx`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vld`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vld(a: *const i8, const IMM: i32) -> m128i;
```

## `lsx_vldx`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vldx(a: *const i8, b: i64) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L298).
