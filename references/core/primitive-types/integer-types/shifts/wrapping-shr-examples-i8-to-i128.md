# Integer types: examples of `wrapping_shr` for `i8`, `i16`, `i32` and `i128`

## `wrapping_shr` for `i8`

```rust
assert_eq!((-128_i8).wrapping_shr(7), -1);
assert_eq!(42_i8.wrapping_shr(8), 42);
assert_eq!(42_i8.wrapping_shr(1).wrapping_shr(7), 0);
assert_eq!((-128_i16).wrapping_shr(64), -128);
assert_eq!(10_i8.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `i16`

```rust
assert_eq!((-128_i16).wrapping_shr(7), -1);
assert_eq!(42_i16.wrapping_shr(16), 42);
assert_eq!(42_i16.wrapping_shr(1).wrapping_shr(15), 0);
assert_eq!((-128_i16).wrapping_shr(64), -128);
assert_eq!(10_i16.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `i32`

```rust
assert_eq!((-128_i32).wrapping_shr(7), -1);
assert_eq!(42_i32.wrapping_shr(32), 42);
assert_eq!(42_i32.wrapping_shr(1).wrapping_shr(31), 0);
assert_eq!((-128_i16).wrapping_shr(64), -128);
assert_eq!(10_i32.wrapping_shr(1025), 5);
```

## `wrapping_shr` for `i128`

```rust
assert_eq!((-128_i128).wrapping_shr(7), -1);
assert_eq!(42_i128.wrapping_shr(128), 42);
assert_eq!(42_i128.wrapping_shr(1).wrapping_shr(127), 0);
assert_eq!((-128_i16).wrapping_shr(64), -128);
assert_eq!(10_i128.wrapping_shr(1025), 5);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
