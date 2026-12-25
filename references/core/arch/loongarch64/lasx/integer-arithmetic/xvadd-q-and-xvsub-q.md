# LASX 128-bit integer add and subtract: `lasx_xvadd_q` and `lasx_xvsub_q`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvadd`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvadd_q(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvsub`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsub_q(a: m256i, b: m256i) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L3347).
