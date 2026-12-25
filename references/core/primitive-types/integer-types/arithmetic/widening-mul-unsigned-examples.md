# Integer types: examples of `widening_mul` for `u8`, `u16` and `u32`

## `widening_mul` for `u8`

```rust
#![feature(widening_mul)]

assert_eq!(u8::MAX.widening_mul(0_u8), 0);
assert_eq!(u8::MAX.widening_mul(u8::MAX), u8::MAX as u16 * u8::MAX as u16);
```

## `widening_mul` for `u16`

```rust
#![feature(widening_mul)]

assert_eq!(u16::MAX.widening_mul(0_u16), 0);
assert_eq!(u16::MAX.widening_mul(u16::MAX), u16::MAX as u32 * u16::MAX as u32);
```

## `widening_mul` for `u32`

```rust
#![feature(widening_mul)]

assert_eq!(u32::MAX.widening_mul(0_u32), 0);
assert_eq!(u32::MAX.widening_mul(u32::MAX), u32::MAX as u64 * u32::MAX as u64);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
