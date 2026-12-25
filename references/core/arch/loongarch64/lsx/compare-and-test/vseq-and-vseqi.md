# LSX integer equality: `lsx_vseq` and `lsx_vseqi`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vseq`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vseq_b(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseq_h(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseq_w(a: m128i, b: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseq_d(a: m128i, b: m128i) -> m128i;
```

## `lsx_vseqi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vseqi_b(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseqi_h(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseqi_w(a: m128i, const IMM: i32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vseqi_d(a: m128i, const IMM: i32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L330).
