# LASX sign extension to wider lanes: `lasx_vext2xv_h_b` to `lasx_vext2xv_d_b`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_vext2xv_h_b`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_h_b(a: m256i) -> m256i;
```

## `lasx_vext2xv_w_h`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_w_h(a: m256i) -> m256i;
```

## `lasx_vext2xv_d_w`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_d_w(a: m256i) -> m256i;
```

## `lasx_vext2xv_w_b`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_w_b(a: m256i) -> m256i;
```

## `lasx_vext2xv_d_h`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_d_h(a: m256i) -> m256i;
```

## `lasx_vext2xv_d_b`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_vext2xv_d_b(a: m256i) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2442).
