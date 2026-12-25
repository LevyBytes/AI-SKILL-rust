# LSX byte logic with a constant: `lsx_vandi_b`, `lsx_vori_b`, `lsx_vnori_b` and `lsx_vxori_b`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vandi`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vandi_b(a: m128i, const IMM8: u32) -> m128i;
```

## `lsx_vori`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vori_b(a: m128i, const IMM8: u32) -> m128i;
```

## `lsx_vnori`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vnori_b(a: m128i, const IMM8: u32) -> m128i;
```

## `lsx_vxori`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vxori_b(a: m128i, const IMM8: u32) -> m128i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L1311).
