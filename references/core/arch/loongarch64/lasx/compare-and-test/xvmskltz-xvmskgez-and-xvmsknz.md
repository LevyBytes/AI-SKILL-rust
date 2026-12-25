# LASX lane masks from signs and zeros: `lasx_xvmskltz`, `lasx_xvmskgez_b` and `lasx_xvmsknz_b`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvmskltz`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmskltz_b(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmskltz_h(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmskltz_w(a: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvmskltz_d(a: m256i) -> m256i;
```

## `lasx_xvmskgez`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmskgez_b(a: m256i) -> m256i;
```

## `lasx_xvmsknz`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvmsknz_b(a: m256i) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2079).
