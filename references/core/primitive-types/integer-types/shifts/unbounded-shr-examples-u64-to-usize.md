# Integer types: examples of `unbounded_shr` for `u64`, `u128` and `usize`

## `unbounded_shr` for `u64` and `usize`

```rust
assert_eq!(0x10_u64.unbounded_shr(4), 0x1);
assert_eq!(0x10_u64.unbounded_shr(129), 0);
assert_eq!(0b1010_u64.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_u64.unbounded_shr(1), 0b101);
assert_eq!(0b1010_u64.unbounded_shr(2), 0b10);
assert_eq!(42_u64.unbounded_shr(64), 0);
assert_eq!(42_u64.unbounded_shr(1).unbounded_shr(63), 0);

let start = u64::rotate_right(13, 4);
let mut running = start;
for i in 0..160 {
    // The unbounded shift right by i is the same as `>> 1` i times
    assert_eq!(running, start.unbounded_shr(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shr(i), i < 64);

    running >>= 1;
}
```

## `unbounded_shr` for `u128`

```rust
assert_eq!(0x10_u128.unbounded_shr(4), 0x1);
assert_eq!(0x10_u128.unbounded_shr(129), 0);
assert_eq!(0b1010_u128.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_u128.unbounded_shr(1), 0b101);
assert_eq!(0b1010_u128.unbounded_shr(2), 0b10);
assert_eq!(42_u128.unbounded_shr(128), 0);
assert_eq!(42_u128.unbounded_shr(1).unbounded_shr(127), 0);

let start = u128::rotate_right(13, 4);
let mut running = start;
for i in 0..160 {
    // The unbounded shift right by i is the same as `>> 1` i times
    assert_eq!(running, start.unbounded_shr(i));
    // Which is not always the case for a wrapping shift
    assert_eq!(running == start.wrapping_shr(i), i < 128);

    running >>= 1;
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
