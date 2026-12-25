# LSX store: `lsx_vst` and `lsx_vstx`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vst`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vst(a: m128i, b: *mut i8, const IMM: i32);
```

## `lsx_vstx`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vstx(a: m128i, b: *mut i8, c: i64);
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L475).
