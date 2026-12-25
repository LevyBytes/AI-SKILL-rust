# Unsigned integer types: examples of `carryless_mul` for `u8`, `u16`, `u32`, `u128` and `usize`

## Examples for `u8`

```rust
#![feature(uint_carryless_mul)]

let a = 0x12u8;
let b = 0x34u8;

assert_eq!(a.carryless_mul(b), 0x28);
```

## Examples for `u16`

```rust
#![feature(uint_carryless_mul)]

let a = 0x9012u16;
let b = 0xcd34u16;

assert_eq!(a.carryless_mul(b), 0x0928);
```

## Examples for `u32`

```rust
#![feature(uint_carryless_mul)]

let a = 0x56789012u32;
let b = 0xf52ecd34u32;

assert_eq!(a.carryless_mul(b), 0x9b980928);
```

## Examples for `u128`

```rust
#![feature(uint_carryless_mul)]

let a = 0x12345678901234567890123456789012u128;
let b = 0x4317e40ab4ddcf05dd358416f52ecd34u128;

assert_eq!(a.carryless_mul(b), 0xb9cf660de35d0c170a6299579b980928);
```

## Examples for `usize`

```rust
#![feature(uint_carryless_mul)]

let a = 0x7890123456789012usize;
let b = 0xdd358416f52ecd34usize;

assert_eq!(a.carryless_mul(b), 0xa6299579b980928);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
