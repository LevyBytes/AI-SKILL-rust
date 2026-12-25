# LSX nonzero tests: `lsx_bnz_b`, `lsx_bnz_h`, `lsx_bnz_w`, `lsx_bnz_d` and `lsx_bnz_v`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_bnz_b`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bnz_b(a: m128i) -> i32;
```

## `lsx_bnz_h`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bnz_h(a: m128i) -> i32;
```

## `lsx_bnz_w`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bnz_w(a: m128i) -> i32;
```

## `lsx_bnz_d`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bnz_d(a: m128i) -> i32;
```

## `lsx_bnz_v`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_bnz_v(a: m128i) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L3616).
