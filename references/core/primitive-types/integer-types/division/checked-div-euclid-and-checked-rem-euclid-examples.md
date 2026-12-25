# Integer types: examples of `checked_div_euclid` for `i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `checked_div_euclid` for `i8`

```rust
assert_eq!((i8::MIN + 1).checked_div_euclid(-1), Some(127));
assert_eq!(i8::MIN.checked_div_euclid(-1), None);
assert_eq!((1i8).checked_div_euclid(0), None);
```

## `checked_div_euclid` for `i16`

```rust
assert_eq!((i16::MIN + 1).checked_div_euclid(-1), Some(32767));
assert_eq!(i16::MIN.checked_div_euclid(-1), None);
assert_eq!((1i16).checked_div_euclid(0), None);
```

## `checked_div_euclid` for `i32`

```rust
assert_eq!((i32::MIN + 1).checked_div_euclid(-1), Some(2147483647));
assert_eq!(i32::MIN.checked_div_euclid(-1), None);
assert_eq!((1i32).checked_div_euclid(0), None);
```

## `checked_div_euclid` for `i128`

```rust
assert_eq!((i128::MIN + 1).checked_div_euclid(-1), Some(170141183460469231731687303715884105727));
assert_eq!(i128::MIN.checked_div_euclid(-1), None);
assert_eq!((1i128).checked_div_euclid(0), None);
```

## `checked_div_euclid` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

```rust
assert_eq!(128u64.checked_div_euclid(2), Some(64));
assert_eq!(1u64.checked_div_euclid(0), None);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
