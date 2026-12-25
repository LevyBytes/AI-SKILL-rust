# LSX constant vectors: `lsx_vldi` and `lsx_vrepli`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vldi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vldi(const IMM: i32) -> m128i;
```

## `lsx_vrepli`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vrepli_b(const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vrepli_h(const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vrepli_w(const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vrepli_d(const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L304).
