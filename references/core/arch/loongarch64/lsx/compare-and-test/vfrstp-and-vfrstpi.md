# LSX `lsx_vfrstp` and `lsx_vfrstpi` on bytes and halfwords

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vfrstp`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrstp_b(a: m128i, b: m128i, c: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrstp_h(a: m128i, b: m128i, c: m128i) -> m128i;
```

## `lsx_vfrstpi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vfrstpi_b(a: m128i, b: m128i, const IMM5: u32) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vfrstpi_h(a: m128i, b: m128i, const IMM5: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1924).
