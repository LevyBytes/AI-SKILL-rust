# Integer types: examples of `wrapping_shl` and `unbounded_shl` for `u8` and `u16`

## `wrapping_shl` for `u8`

```rust
assert_eq!(1_u8.wrapping_shl(7), 128);
assert_eq!(0b101_u8.wrapping_shl(0), 0b101);
assert_eq!(0b101_u8.wrapping_shl(1), 0b1010);
assert_eq!(0b101_u8.wrapping_shl(2), 0b10100);
assert_eq!(u8::MAX.wrapping_shl(2), u8::MAX - 3);
assert_eq!(42_u8.wrapping_shl(8), 42);
assert_eq!(42_u8.wrapping_shl(1).wrapping_shl(7), 0);
assert_eq!(1_u8.wrapping_shl(128), 1);
assert_eq!(5_u8.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `u8`

```rust
assert_eq!(0x1_u8.unbounded_shl(4), 0x10);
assert_eq!(0x1_u8.unbounded_shl(129), 0);
assert_eq!(0b101_u8.unbounded_shl(0), 0b101);
assert_eq!(0b101_u8.unbounded_shl(1), 0b1010);
assert_eq!(0b101_u8.unbounded_shl(2), 0b10100);
assert_eq!(42_u8.unbounded_shl(8), 0);
assert_eq!(42_u8.unbounded_shl(1).unbounded_shl(7), 0);

let start : u8 = 13;
let mut running = start;
for i in 0..160 {
    // The unbounded shift left by i is the same as `<< 1` i times
    assert_eq!(running, start.unbounded_shl(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shl(i), i < 8);

    running <<= 1;
}
```

## `wrapping_shl` for `u16`

```rust
assert_eq!(1_u16.wrapping_shl(7), 128);
assert_eq!(0b101_u16.wrapping_shl(0), 0b101);
assert_eq!(0b101_u16.wrapping_shl(1), 0b1010);
assert_eq!(0b101_u16.wrapping_shl(2), 0b10100);
assert_eq!(u16::MAX.wrapping_shl(2), u16::MAX - 3);
assert_eq!(42_u16.wrapping_shl(16), 42);
assert_eq!(42_u16.wrapping_shl(1).wrapping_shl(15), 0);
assert_eq!(1_u16.wrapping_shl(128), 1);
assert_eq!(5_u16.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `u16`

```rust
assert_eq!(0x1_u16.unbounded_shl(4), 0x10);
assert_eq!(0x1_u16.unbounded_shl(129), 0);
assert_eq!(0b101_u16.unbounded_shl(0), 0b101);
assert_eq!(0b101_u16.unbounded_shl(1), 0b1010);
assert_eq!(0b101_u16.unbounded_shl(2), 0b10100);
assert_eq!(42_u16.unbounded_shl(16), 0);
assert_eq!(42_u16.unbounded_shl(1).unbounded_shl(15), 0);

let start : u16 = 13;
let mut running = start;
for i in 0..160 {
    // The unbounded shift left by i is the same as `<< 1` i times
    assert_eq!(running, start.unbounded_shl(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shl(i), i < 16);

    running <<= 1;
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
