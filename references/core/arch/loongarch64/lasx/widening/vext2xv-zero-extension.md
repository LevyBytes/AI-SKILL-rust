# LASX zero extension to wider lanes: `lasx_vext2xv_hu_bu` to `lasx_vext2xv_du_bu`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_vext2xv_hu_bu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_hu_bu(a: m256i) -> m256i;
```

## `lasx_vext2xv_wu_hu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_wu_hu(a: m256i) -> m256i;
```

## `lasx_vext2xv_du_wu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_du_wu(a: m256i) -> m256i;
```

## `lasx_vext2xv_wu_bu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_wu_bu(a: m256i) -> m256i;
```

## `lasx_vext2xv_du_hu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_du_hu(a: m256i) -> m256i;
```

## `lasx_vext2xv_du_bu`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_du_bu(a: m256i) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2484).
