# Halves of a LASX vector: `lasx_extract_128_lo`, `lasx_extract_128_hi`, `lasx_insert_128_lo` and `lasx_insert_128_hi`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_extract_128_lo`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_lo(a: m256i) -> m128i;
```

## `lasx_extract_128_lo_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_lo_s(a: m256) -> m128;
```

## `lasx_extract_128_lo_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_lo_d(a: m256d) -> m128d;
```

## `lasx_extract_128_hi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_hi(a: m256i) -> m128i;
```

## `lasx_extract_128_hi_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_hi_s(a: m256) -> m128;
```

## `lasx_extract_128_hi_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_extract_128_hi_d(a: m256d) -> m128d;
```

## `lasx_insert_128_lo`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_lo(a: m256i, b: m128i) -> m256i;
```

## `lasx_insert_128_lo_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_lo_s(a: m256, b: m128) -> m256;
```

## `lasx_insert_128_lo_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_lo_d(a: m256d, b: m128d) -> m256d;
```

## `lasx_insert_128_hi`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_hi(a: m256i, b: m128i) -> m256i;
```

## `lasx_insert_128_hi_s`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_hi_s(a: m256, b: m128) -> m256;
```

## `lasx_insert_128_hi_d`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_insert_128_hi_d(a: m256d, b: m128d) -> m256d;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L4364).
