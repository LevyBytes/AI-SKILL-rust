# Unsigned integer types: examples of `bit_width` for `u8`, `u16`, `u32` and `u128`

## Examples for `u8`

```rust
assert_eq!(0_u8.bit_width(), 0);
assert_eq!(0b111_u8.bit_width(), 3);
assert_eq!(0b1110_u8.bit_width(), 4);
assert_eq!(u8::MAX.bit_width(), 8);
```

## Examples for `u16`

```rust
assert_eq!(0_u16.bit_width(), 0);
assert_eq!(0b111_u16.bit_width(), 3);
assert_eq!(0b1110_u16.bit_width(), 4);
assert_eq!(u16::MAX.bit_width(), 16);
```

## Examples for `u32`

```rust
assert_eq!(0_u32.bit_width(), 0);
assert_eq!(0b111_u32.bit_width(), 3);
assert_eq!(0b1110_u32.bit_width(), 4);
assert_eq!(u32::MAX.bit_width(), 32);
```

## Examples for `u128`

```rust
assert_eq!(0_u128.bit_width(), 0);
assert_eq!(0b111_u128.bit_width(), 3);
assert_eq!(0b1110_u128.bit_width(), 4);
assert_eq!(u128::MAX.bit_width(), 128);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
