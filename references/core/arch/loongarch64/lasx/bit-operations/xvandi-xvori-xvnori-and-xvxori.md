# LASX byte logic with a constant: `lasx_xvandi_b`, `lasx_xvori_b`, `lasx_xvnori_b` and `lasx_xvxori_b`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvandi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvandi_b(a: m256i, const IMM8: u32) -> m256i;
```

## `lasx_xvori`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvori_b(a: m256i, const IMM8: u32) -> m256i;
```

## `lasx_xvnori`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvnori_b(a: m256i, const IMM8: u32) -> m256i;
```

## `lasx_xvxori`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvxori_b(a: m256i, const IMM8: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L1370).
