# Integer types: examples of `checked_shl` and `overflowing_shl` for `i8`, `i16`, `i32` and `i128`

## `checked_shl` for `i8`

```rust
assert_eq!(0x1i8.checked_shl(4), Some(0x10));
assert_eq!(0x1i8.checked_shl(129), None);
assert_eq!(0x10i8.checked_shl(7), Some(0));
```

## `overflowing_shl` for `i8`

```rust
assert_eq!(0x1i8.overflowing_shl(4), (0x10, false));
assert_eq!(0x1i32.overflowing_shl(36), (0x10, true));
assert_eq!(0x10i8.overflowing_shl(7), (0, false));
```

## `checked_shl` for `i16`

```rust
assert_eq!(0x1i16.checked_shl(4), Some(0x10));
assert_eq!(0x1i16.checked_shl(129), None);
assert_eq!(0x10i16.checked_shl(15), Some(0));
```

## `overflowing_shl` for `i16`

```rust
assert_eq!(0x1i16.overflowing_shl(4), (0x10, false));
assert_eq!(0x1i32.overflowing_shl(36), (0x10, true));
assert_eq!(0x10i16.overflowing_shl(15), (0, false));
```

## `checked_shl` for `i32`

```rust
assert_eq!(0x1i32.checked_shl(4), Some(0x10));
assert_eq!(0x1i32.checked_shl(129), None);
assert_eq!(0x10i32.checked_shl(31), Some(0));
```

## `overflowing_shl` for `i32`

```rust
assert_eq!(0x1i32.overflowing_shl(4), (0x10, false));
assert_eq!(0x1i32.overflowing_shl(36), (0x10, true));
assert_eq!(0x10i32.overflowing_shl(31), (0, false));
```

## `checked_shl` for `i128`

```rust
assert_eq!(0x1i128.checked_shl(4), Some(0x10));
assert_eq!(0x1i128.checked_shl(129), None);
assert_eq!(0x10i128.checked_shl(127), Some(0));
```

## `overflowing_shl` for `i128`

```rust
assert_eq!(0x1i128.overflowing_shl(4), (0x10, false));
assert_eq!(0x1i32.overflowing_shl(36), (0x10, true));
assert_eq!(0x10i128.overflowing_shl(127), (0, false));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
