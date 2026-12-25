# LASX float to integer, rounding up: `lasx_xvftintrp`, `lasx_xvftintrpl` and `lasx_xvftintrph`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvftintrp`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrp_w_s(a: m256) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrp_l_d(a: m256d) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrp_w_d(a: m256d, b: m256d) -> m256i;
```

## `lasx_xvftintrpl`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrpl_l_s(a: m256) -> m256i;
```

## `lasx_xvftintrph`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvftintrph_l_s(a: m256) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2149).
