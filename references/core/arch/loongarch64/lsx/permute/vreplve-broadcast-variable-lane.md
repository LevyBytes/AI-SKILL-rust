# LSX broadcast of a lane chosen at run time: `lsx_vreplve`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vreplve`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vreplve_b(a: m128i, b: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplve_h(a: m128i, b: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplve_w(a: m128i, b: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vreplve_d(a: m128i, b: i32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1261).
