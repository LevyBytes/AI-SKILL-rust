# LSX shifts by whole bytes: `lsx_vbsll_v` and `lsx_vbsrl_v`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vbsll`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbsll_v(a: m128i, const IMM: u32) -> m128i;
```

## `lsx_vbsrl`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vbsrl_v(a: m128i, const IMM: u32) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L520).
