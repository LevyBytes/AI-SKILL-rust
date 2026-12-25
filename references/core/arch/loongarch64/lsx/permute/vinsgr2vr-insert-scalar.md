# LSX insert from a general register: `lsx_vinsgr2vr`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vinsgr`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vinsgr2vr_b(a: m128i, b: i32, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vinsgr2vr_h(a: m128i, b: i32, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vinsgr2vr_w(a: m128i, b: i32, const IMM: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vinsgr2vr_d(a: m128i, b: i64, const IMM: u32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L572).
