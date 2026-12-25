# LASX zero tests: `lasx_xbz_b`, `lasx_xbz_h`, `lasx_xbz_w`, `lasx_xbz_d` and `lasx_xbz_v`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xbz_b`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbz_b(a: m256i) -> i32;
```

## `lasx_xbz_h`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbz_h(a: m256i) -> i32;
```

## `lasx_xbz_w`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbz_w(a: m256i) -> i32;
```

## `lasx_xbz_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbz_d(a: m256i) -> i32;
```

## `lasx_xbz_v`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xbz_v(a: m256i) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L3933).
