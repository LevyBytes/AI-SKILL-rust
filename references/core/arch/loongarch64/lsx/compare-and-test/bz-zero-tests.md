# LSX zero tests: `lsx_bz_b`, `lsx_bz_h`, `lsx_bz_w`, `lsx_bz_d` and `lsx_bz_v`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_bz_b`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bz_b(a: m128i) -> i32;
```

## `lsx_bz_h`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bz_h(a: m128i) -> i32;
```

## `lsx_bz_w`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bz_w(a: m128i) -> i32;
```

## `lsx_bz_d`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bz_d(a: m128i) -> i32;
```

## `lsx_bz_v`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bz_v(a: m128i) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3651).
