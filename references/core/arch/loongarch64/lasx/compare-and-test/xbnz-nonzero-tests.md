# LASX nonzero tests: `lasx_xbnz_b`, `lasx_xbnz_h`, `lasx_xbnz_w`, `lasx_xbnz_d` and `lasx_xbnz_v`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xbnz_b`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbnz_b(a: m256i) -> i32;
```

## `lasx_xbnz_h`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbnz_h(a: m256i) -> i32;
```

## `lasx_xbnz_w`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbnz_w(a: m256i) -> i32;
```

## `lasx_xbnz_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbnz_d(a: m256i) -> i32;
```

## `lasx_xbnz_v`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbnz_v(a: m256i) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L3898).
