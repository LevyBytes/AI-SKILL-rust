# Integer types: examples of `unbounded_shr` for `u8`, `u16` and `u32`

## `unbounded_shr` for `u8`

```rust
assert_eq!(0x10_u8.unbounded_shr(4), 0x1);
assert_eq!(0x10_u8.unbounded_shr(129), 0);
assert_eq!(0b1010_u8.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_u8.unbounded_shr(1), 0b101);
assert_eq!(0b1010_u8.unbounded_shr(2), 0b10);
assert_eq!(42_u8.unbounded_shr(8), 0);
assert_eq!(42_u8.unbounded_shr(1).unbounded_shr(7), 0);

let start = u8::rotate_right(13, 4);
let mut running = start;
for i in 0..160 {
    // The unbounded shift right by i is the same as `>> 1` i times
    assert_eq!(running, start.unbounded_shr(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shr(i), i < 8);

    running >>= 1;
}
```

## `unbounded_shr` for `u16`

```rust
assert_eq!(0x10_u16.unbounded_shr(4), 0x1);
assert_eq!(0x10_u16.unbounded_shr(129), 0);
assert_eq!(0b1010_u16.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_u16.unbounded_shr(1), 0b101);
assert_eq!(0b1010_u16.unbounded_shr(2), 0b10);
assert_eq!(42_u16.unbounded_shr(16), 0);
assert_eq!(42_u16.unbounded_shr(1).unbounded_shr(15), 0);

let start = u16::rotate_right(13, 4);
let mut running = start;
for i in 0..160 {
    // The unbounded shift right by i is the same as `>> 1` i times
    assert_eq!(running, start.unbounded_shr(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shr(i), i < 16);

    running >>= 1;
}
```

## `unbounded_shr` for `u32`

```rust
assert_eq!(0x10_u32.unbounded_shr(4), 0x1);
assert_eq!(0x10_u32.unbounded_shr(129), 0);
assert_eq!(0b1010_u32.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_u32.unbounded_shr(1), 0b101);
assert_eq!(0b1010_u32.unbounded_shr(2), 0b10);
assert_eq!(42_u32.unbounded_shr(32), 0);
assert_eq!(42_u32.unbounded_shr(1).unbounded_shr(31), 0);

let start = u32::rotate_right(13, 4);
let mut running = start;
for i in 0..160 {
    // The unbounded shift right by i is the same as `>> 1` i times
    assert_eq!(running, start.unbounded_shr(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shr(i), i < 32);

    running >>= 1;
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
