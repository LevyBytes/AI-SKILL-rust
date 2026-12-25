# Integer types: examples of `checked_shl` and `overflowing_shl` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `checked_shl` for `u8`

```rust
assert_eq!(0x1u8.checked_shl(4), Some(0x10));
assert_eq!(0x10u8.checked_shl(129), None);
assert_eq!(0x10u8.checked_shl(7), Some(0));
```

## `overflowing_shl` for `u8`

```rust
assert_eq!(0x1u8.overflowing_shl(4), (0x10, false));
assert_eq!(0x1u8.overflowing_shl(132), (0x10, true));
assert_eq!(0x10u8.overflowing_shl(7), (0, false));
```

## `checked_shl` for `u16`

```rust
assert_eq!(0x1u16.checked_shl(4), Some(0x10));
assert_eq!(0x10u16.checked_shl(129), None);
assert_eq!(0x10u16.checked_shl(15), Some(0));
```

## `overflowing_shl` for `u16`

```rust
assert_eq!(0x1u16.overflowing_shl(4), (0x10, false));
assert_eq!(0x1u16.overflowing_shl(132), (0x10, true));
assert_eq!(0x10u16.overflowing_shl(15), (0, false));
```

## `checked_shl` for `u32`

```rust
assert_eq!(0x1u32.checked_shl(4), Some(0x10));
assert_eq!(0x10u32.checked_shl(129), None);
assert_eq!(0x10u32.checked_shl(31), Some(0));
```

## `overflowing_shl` for `u32`

```rust
assert_eq!(0x1u32.overflowing_shl(4), (0x10, false));
assert_eq!(0x1u32.overflowing_shl(132), (0x10, true));
assert_eq!(0x10u32.overflowing_shl(31), (0, false));
```

## `checked_shl` for `u64` and `usize`

```rust
assert_eq!(0x1u64.checked_shl(4), Some(0x10));
assert_eq!(0x10u64.checked_shl(129), None);
assert_eq!(0x10u64.checked_shl(63), Some(0));
```

## `overflowing_shl` for `u64` and `usize`

```rust
assert_eq!(0x1u64.overflowing_shl(4), (0x10, false));
assert_eq!(0x1u64.overflowing_shl(132), (0x10, true));
assert_eq!(0x10u64.overflowing_shl(63), (0, false));
```

## `checked_shl` for `u128`

```rust
assert_eq!(0x1u128.checked_shl(4), Some(0x10));
assert_eq!(0x10u128.checked_shl(129), None);
assert_eq!(0x10u128.checked_shl(127), Some(0));
```

## `overflowing_shl` for `u128`

```rust
assert_eq!(0x1u128.overflowing_shl(4), (0x10, false));
assert_eq!(0x1u128.overflowing_shl(132), (0x10, true));
assert_eq!(0x10u128.overflowing_shl(127), (0, false));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
