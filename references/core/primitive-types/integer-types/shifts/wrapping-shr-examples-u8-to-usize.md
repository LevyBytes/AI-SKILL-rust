# Integer types: examples of `wrapping_shr` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `wrapping_shr` for `u8`

```rust
assert_eq!(128_u8.wrapping_shr(7), 1);
assert_eq!(0b1010_u8.wrapping_shr(0), 0b1010);
assert_eq!(0b1010_u8.wrapping_shr(1), 0b101);
assert_eq!(0b1010_u8.wrapping_shr(2), 0b10);
assert_eq!(u8::MAX.wrapping_shr(1), i8::MAX.cast_unsigned());
assert_eq!(42_u8.wrapping_shr(8), 42);
assert_eq!(42_u8.wrapping_shr(1).wrapping_shr(7), 0);
assert_eq!(128_u8.wrapping_shr(128), 128);
assert_eq!(10_u8.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `u16`

```rust
assert_eq!(128_u16.wrapping_shr(7), 1);
assert_eq!(0b1010_u16.wrapping_shr(0), 0b1010);
assert_eq!(0b1010_u16.wrapping_shr(1), 0b101);
assert_eq!(0b1010_u16.wrapping_shr(2), 0b10);
assert_eq!(u16::MAX.wrapping_shr(1), i16::MAX.cast_unsigned());
assert_eq!(42_u16.wrapping_shr(16), 42);
assert_eq!(42_u16.wrapping_shr(1).wrapping_shr(15), 0);
assert_eq!(128_u16.wrapping_shr(128), 128);
assert_eq!(10_u16.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `u32`

```rust
assert_eq!(128_u32.wrapping_shr(7), 1);
assert_eq!(0b1010_u32.wrapping_shr(0), 0b1010);
assert_eq!(0b1010_u32.wrapping_shr(1), 0b101);
assert_eq!(0b1010_u32.wrapping_shr(2), 0b10);
assert_eq!(u32::MAX.wrapping_shr(1), i32::MAX.cast_unsigned());
assert_eq!(42_u32.wrapping_shr(32), 42);
assert_eq!(42_u32.wrapping_shr(1).wrapping_shr(31), 0);
assert_eq!(128_u32.wrapping_shr(128), 128);
assert_eq!(10_u32.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `u64` and `usize`

```rust
assert_eq!(128_u64.wrapping_shr(7), 1);
assert_eq!(0b1010_u64.wrapping_shr(0), 0b1010);
assert_eq!(0b1010_u64.wrapping_shr(1), 0b101);
assert_eq!(0b1010_u64.wrapping_shr(2), 0b10);
assert_eq!(u64::MAX.wrapping_shr(1), i64::MAX.cast_unsigned());
assert_eq!(42_u64.wrapping_shr(64), 42);
assert_eq!(42_u64.wrapping_shr(1).wrapping_shr(63), 0);
assert_eq!(128_u64.wrapping_shr(128), 128);
assert_eq!(10_u64.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `u128`

```rust
assert_eq!(128_u128.wrapping_shr(7), 1);
assert_eq!(0b1010_u128.wrapping_shr(0), 0b1010);
assert_eq!(0b1010_u128.wrapping_shr(1), 0b101);
assert_eq!(0b1010_u128.wrapping_shr(2), 0b10);
assert_eq!(u128::MAX.wrapping_shr(1), i128::MAX.cast_unsigned());
assert_eq!(42_u128.wrapping_shr(128), 42);
assert_eq!(42_u128.wrapping_shr(1).wrapping_shr(127), 0);
assert_eq!(128_u128.wrapping_shr(128), 128);
assert_eq!(10_u128.wrapping_shr(1025), 5);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
