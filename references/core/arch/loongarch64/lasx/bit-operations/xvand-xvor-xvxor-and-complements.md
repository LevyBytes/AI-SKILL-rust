# LASX whole-vector logic: `lasx_xvand`, `lasx_xvandn`, `lasx_xvor`, `lasx_xvorn`, `lasx_xvnor` and `lasx_xvxor`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvand`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvand_v(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvandn`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvandn_v(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvor`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvor_v(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvorn`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvorn_v(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvnor`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvnor_v(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvxor`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvxor_v(a: m256i, b: m256i) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L700).
