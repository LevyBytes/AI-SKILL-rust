# LASX vectors from LSX vectors: `lasx_cast_128` and `lasx_concat_128` with their `_s` and `_d` forms

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_cast_128`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_cast_128(a: m128i) -> m256i;
```

## `lasx_cast_128_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_cast_128_s(a: m128) -> m256;
```

## `lasx_cast_128_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_cast_128_d(a: m128d) -> m256d;
```

## `lasx_concat_128`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_concat_128(a: m128i, b: m128i) -> m256i;
```

## `lasx_concat_128_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_concat_128_s(a: m128, b: m128) -> m256;
```

## `lasx_concat_128_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_concat_128_d(a: m128d, b: m128d) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L4308).
