# LoongArch64 checksums: the `crc_w` and `crcc_w` functions for bytes, halfwords, words and doublewords

LoongArch64 system intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch` unless an entry says otherwise.

## `crc_w_b_w`

```rust
/// Calculate the CRC value using the IEEE 802.3 polynomial (0xEDB88320)
// Stable since 1.98.0
pub fn crc_w_b_w(a: i8, b: i32) -> i32;
```

## `crc_w_h_w`

```rust
/// Calculate the CRC value using the IEEE 802.3 polynomial (0xEDB88320)
// Stable since 1.98.0
pub fn crc_w_h_w(a: i16, b: i32) -> i32;
```

## `crc_w_w_w`

```rust
/// Calculate the CRC value using the IEEE 802.3 polynomial (0xEDB88320)
// Stable since 1.98.0
pub fn crc_w_w_w(a: i32, b: i32) -> i32;
```

## `crc_w_d_w`

```rust
/// Calculate the CRC value using the IEEE 802.3 polynomial (0xEDB88320)
// Stable since 1.98.0
pub fn crc_w_d_w(a: i64, b: i32) -> i32;
```

## `crcc_w_b_w`

```rust
/// Calculate the CRC value using the Castagnoli polynomial (0x82F63B78)
// Stable since 1.98.0
pub fn crcc_w_b_w(a: i8, b: i32) -> i32;
```

## `crcc_w_h_w`

```rust
/// Calculate the CRC value using the Castagnoli polynomial (0x82F63B78)
// Stable since 1.98.0
pub fn crcc_w_h_w(a: i16, b: i32) -> i32;
```

## `crcc_w_w_w`

```rust
/// Calculate the CRC value using the Castagnoli polynomial (0x82F63B78)
// Stable since 1.98.0
pub fn crcc_w_w_w(a: i32, b: i32) -> i32;
```

## `crcc_w_d_w`

```rust
/// Calculate the CRC value using the Castagnoli polynomial (0x82F63B78)
// Stable since 1.98.0
pub fn crcc_w_d_w(a: i64, b: i32) -> i32;
```

Source: [`loongarch64`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/mod.rs#L66).
