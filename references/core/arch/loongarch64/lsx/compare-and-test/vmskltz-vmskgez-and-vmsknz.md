# LSX lane masks from signs and zeros: `lsx_vmskltz`, `lsx_vmskgez_b` and `lsx_vmsknz_b`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vmskltz`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmskltz_b(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmskltz_h(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmskltz_w(a: m128i) -> m128i;

#[target_feature(enable = "lsx")]
pub fn lsx_vmskltz_d(a: m128i) -> m128i;
```

## `lsx_vmskgez`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmskgez_b(a: m128i) -> m128i;
```

## `lsx_vmsknz`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vmsknz_b(a: m128i) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1974).
