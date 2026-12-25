# LSX 128-bit integer add and subtract: `lsx_vadd_q` and `lsx_vsub_q`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vadd`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vadd_q(a: m128i, b: m128i) -> m128i;
```

## `lsx_vsub`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vsub_q(a: m128i, b: m128i) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L2992).
