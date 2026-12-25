# LSX broadcast from a general register: `lsx_vreplgr2vr`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vreplgr`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vreplgr2vr_b(a: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplgr2vr_h(a: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplgr2vr_w(a: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplgr2vr_d(a: i64) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L291).
