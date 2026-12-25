# Unsigned integer types: examples of `widening_carryless_mul` for `u8`, `u16` and `u32`

## `widening_carryless_mul` for `u8`

```rust
#![feature(uint_carryless_mul)]

assert_eq!(u8::MAX.widening_carryless_mul(u8::MAX), u16::MAX / 3);
```

## `widening_carryless_mul` for `u16`

```rust
#![feature(uint_carryless_mul)]

assert_eq!(u16::MAX.widening_carryless_mul(u16::MAX), u32::MAX / 3);
```

## `widening_carryless_mul` for `u32`

```rust
#![feature(uint_carryless_mul)]

assert_eq!(u32::MAX.widening_carryless_mul(u32::MAX), u64::MAX / 3);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L617).
