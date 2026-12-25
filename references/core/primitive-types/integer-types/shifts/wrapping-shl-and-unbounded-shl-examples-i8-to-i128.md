# Integer types: examples of `wrapping_shl` and `unbounded_shl` for `i8`, `i16`, `i32` and `i128`

## `wrapping_shl` for `i8`

```rust
assert_eq!((-1_i8).wrapping_shl(7), -128);
assert_eq!(42_i8.wrapping_shl(8), 42);
assert_eq!(42_i8.wrapping_shl(1).wrapping_shl(7), 0);
assert_eq!((-1_i8).wrapping_shl(128), -1);
assert_eq!(5_i8.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `i8`

```rust
assert_eq!(0x1_i8.unbounded_shl(4), 0x10);
assert_eq!(0x1_i8.unbounded_shl(129), 0);
assert_eq!(0b101_i8.unbounded_shl(0), 0b101);
assert_eq!(0b101_i8.unbounded_shl(1), 0b1010);
assert_eq!(0b101_i8.unbounded_shl(2), 0b10100);
assert_eq!(42_i8.unbounded_shl(8), 0);
assert_eq!(42_i8.unbounded_shl(1).unbounded_shl(7), 0);
assert_eq!((-13_i8).unbounded_shl(8), 0);
assert_eq!((-13_i8).unbounded_shl(1).unbounded_shl(7), 0);
```

## `wrapping_shl` for `i16`

```rust
assert_eq!((-1_i16).wrapping_shl(7), -128);
assert_eq!(42_i16.wrapping_shl(16), 42);
assert_eq!(42_i16.wrapping_shl(1).wrapping_shl(15), 0);
assert_eq!((-1_i16).wrapping_shl(128), -1);
assert_eq!(5_i16.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `i16`

```rust
assert_eq!(0x1_i16.unbounded_shl(4), 0x10);
assert_eq!(0x1_i16.unbounded_shl(129), 0);
assert_eq!(0b101_i16.unbounded_shl(0), 0b101);
assert_eq!(0b101_i16.unbounded_shl(1), 0b1010);
assert_eq!(0b101_i16.unbounded_shl(2), 0b10100);
assert_eq!(42_i16.unbounded_shl(16), 0);
assert_eq!(42_i16.unbounded_shl(1).unbounded_shl(15), 0);
assert_eq!((-13_i16).unbounded_shl(16), 0);
assert_eq!((-13_i16).unbounded_shl(1).unbounded_shl(15), 0);
```

## `wrapping_shl` for `i32`

```rust
assert_eq!((-1_i32).wrapping_shl(7), -128);
assert_eq!(42_i32.wrapping_shl(32), 42);
assert_eq!(42_i32.wrapping_shl(1).wrapping_shl(31), 0);
assert_eq!((-1_i32).wrapping_shl(128), -1);
assert_eq!(5_i32.wrapping_shl(1025), 10);
```

## `unbounded_shl` for `i32`

```rust
assert_eq!(0x1_i32.unbounded_shl(4), 0x10);
assert_eq!(0x1_i32.unbounded_shl(129), 0);
assert_eq!(0b101_i32.unbounded_shl(0), 0b101);
assert_eq!(0b101_i32.unbounded_shl(1), 0b1010);
assert_eq!(0b101_i32.unbounded_shl(2), 0b10100);
assert_eq!(42_i32.unbounded_shl(32), 0);
assert_eq!(42_i32.unbounded_shl(1).unbounded_shl(31), 0);
assert_eq!((-13_i32).unbounded_shl(32), 0);
assert_eq!((-13_i32).unbounded_shl(1).unbounded_shl(31), 0);
```

## `wrapping_shl` for `i128`

```rust
assert_eq!((-1_i128).wrapping_shl(7), -128);
assert_eq!(42_i128.wrapping_shl(128), 42);
assert_eq!(42_i128.wrapping_shl(1).wrapping_shl(127), 0);
assert_eq!((-1_i128).wrapping_shl(128), -1);
assert_eq!(5_i128.wrapping_shl(1025), 10);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
