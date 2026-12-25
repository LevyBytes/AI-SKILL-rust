# Integer types: examples of `wrapping_shl` and `unbounded_shl` for `u32`, `u64` and `usize`

## `wrapping_shl` for `u32`

```rust
assert_eq!(1_u32.wrapping_shl(7), 128);
assert_eq!(0b101_u32.wrapping_shl(0), 0b101);
assert_eq!(0b101_u32.wrapping_shl(1), 0b1010);
assert_eq!(0b101_u32.wrapping_shl(2), 0b10100);
assert_eq!(u32::MAX.wrapping_shl(2), u32::MAX - 3);
assert_eq!(42_u32.wrapping_shl(32), 42);
assert_eq!(42_u32.wrapping_shl(1).wrapping_shl(31), 0);
assert_eq!(1_u32.wrapping_shl(128), 1);
assert_eq!(5_u32.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `u32`

```rust
assert_eq!(0x1_u32.unbounded_shl(4), 0x10);
assert_eq!(0x1_u32.unbounded_shl(129), 0);
assert_eq!(0b101_u32.unbounded_shl(0), 0b101);
assert_eq!(0b101_u32.unbounded_shl(1), 0b1010);
assert_eq!(0b101_u32.unbounded_shl(2), 0b10100);
assert_eq!(42_u32.unbounded_shl(32), 0);
assert_eq!(42_u32.unbounded_shl(1).unbounded_shl(31), 0);

let start : u32 = 13;
let mut running = start;
for i in 0..160 {
    // The unbounded shift left by i is the same as `<< 1` i times
    assert_eq!(running, start.unbounded_shl(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shl(i), i < 32);

    running <<= 1;
}
```

## `wrapping_shl` for `u64` and `usize`

```rust
assert_eq!(1_u64.wrapping_shl(7), 128);
assert_eq!(0b101_u64.wrapping_shl(0), 0b101);
assert_eq!(0b101_u64.wrapping_shl(1), 0b1010);
assert_eq!(0b101_u64.wrapping_shl(2), 0b10100);
assert_eq!(u64::MAX.wrapping_shl(2), u64::MAX - 3);
assert_eq!(42_u64.wrapping_shl(64), 42);
assert_eq!(42_u64.wrapping_shl(1).wrapping_shl(63), 0);
assert_eq!(1_u64.wrapping_shl(128), 1);
assert_eq!(5_u64.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `u64` and `usize`

```rust
assert_eq!(0x1_u64.unbounded_shl(4), 0x10);
assert_eq!(0x1_u64.unbounded_shl(129), 0);
assert_eq!(0b101_u64.unbounded_shl(0), 0b101);
assert_eq!(0b101_u64.unbounded_shl(1), 0b1010);
assert_eq!(0b101_u64.unbounded_shl(2), 0b10100);
assert_eq!(42_u64.unbounded_shl(64), 0);
assert_eq!(42_u64.unbounded_shl(1).unbounded_shl(63), 0);

let start : u64 = 13;
let mut running = start;
for i in 0..160 {
    // The unbounded shift left by i is the same as `<< 1` i times
    assert_eq!(running, start.unbounded_shl(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shl(i), i < 64);

    running <<= 1;
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
