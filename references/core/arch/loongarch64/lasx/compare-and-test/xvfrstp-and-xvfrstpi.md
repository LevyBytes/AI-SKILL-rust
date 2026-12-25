# LASX `lasx_xvfrstp` and `lasx_xvfrstpi` on bytes and halfwords

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvfrstp`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrstp_b(a: m256i, b: m256i, c: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrstp_h(a: m256i, b: m256i, c: m256i) -> m256i;
```

## `lasx_xvfrstpi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvfrstpi_b(a: m256i, b: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvfrstpi_h(a: m256i, b: m256i, const IMM5: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2020).
