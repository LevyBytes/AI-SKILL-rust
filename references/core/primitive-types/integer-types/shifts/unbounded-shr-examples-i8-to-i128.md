# Integer types: examples of `unbounded_shr` for `i8`, `i16`, `i32` and `i128`

## `unbounded_shr` for `i8`

```rust
assert_eq!(0x10_i8.unbounded_shr(4), 0x1);
assert_eq!(0x10_i8.unbounded_shr(129), 0);
assert_eq!(i8::MIN.unbounded_shr(129), -1);
assert_eq!(0b1010_i8.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_i8.unbounded_shr(1), 0b101);
assert_eq!(0b1010_i8.unbounded_shr(2), 0b10);
assert_eq!(42_i8.unbounded_shr(8), 0);
assert_eq!(42_i8.unbounded_shr(1).unbounded_shr(7), 0);
assert_eq!((-13_i8).unbounded_shr(8), -1);
assert_eq!((-13_i8).unbounded_shr(1).unbounded_shr(7), -1);
```

## `unbounded_shr` for `i16`

```rust
assert_eq!(0x10_i16.unbounded_shr(4), 0x1);
assert_eq!(0x10_i16.unbounded_shr(129), 0);
assert_eq!(i16::MIN.unbounded_shr(129), -1);
assert_eq!(0b1010_i16.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_i16.unbounded_shr(1), 0b101);
assert_eq!(0b1010_i16.unbounded_shr(2), 0b10);
assert_eq!(42_i16.unbounded_shr(16), 0);
assert_eq!(42_i16.unbounded_shr(1).unbounded_shr(15), 0);
assert_eq!((-13_i16).unbounded_shr(16), -1);
assert_eq!((-13_i16).unbounded_shr(1).unbounded_shr(15), -1);
```

## `unbounded_shr` for `i32`

```rust
assert_eq!(0x10_i32.unbounded_shr(4), 0x1);
assert_eq!(0x10_i32.unbounded_shr(129), 0);
assert_eq!(i32::MIN.unbounded_shr(129), -1);
assert_eq!(0b1010_i32.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_i32.unbounded_shr(1), 0b101);
assert_eq!(0b1010_i32.unbounded_shr(2), 0b10);
assert_eq!(42_i32.unbounded_shr(32), 0);
assert_eq!(42_i32.unbounded_shr(1).unbounded_shr(31), 0);
assert_eq!((-13_i32).unbounded_shr(32), -1);
assert_eq!((-13_i32).unbounded_shr(1).unbounded_shr(31), -1);
```

## `unbounded_shr` for `i128`

```rust
assert_eq!(0x10_i128.unbounded_shr(4), 0x1);
assert_eq!(0x10_i128.unbounded_shr(129), 0);
assert_eq!(i128::MIN.unbounded_shr(129), -1);
assert_eq!(0b1010_i128.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_i128.unbounded_shr(1), 0b101);
assert_eq!(0b1010_i128.unbounded_shr(2), 0b10);
assert_eq!(42_i128.unbounded_shr(128), 0);
assert_eq!(42_i128.unbounded_shr(1).unbounded_shr(127), 0);
assert_eq!((-13_i128).unbounded_shr(128), -1);
assert_eq!((-13_i128).unbounded_shr(1).unbounded_shr(127), -1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
