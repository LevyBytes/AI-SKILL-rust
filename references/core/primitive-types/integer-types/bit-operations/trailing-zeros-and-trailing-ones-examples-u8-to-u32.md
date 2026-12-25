# Integer types: examples of `trailing_zeros` and `trailing_ones` for `u8`, `u16` and `u32`

## `trailing_zeros` for `u8`

```rust
let n = 0b0101000u8;
assert_eq!(n.trailing_zeros(), 3);

let zero = 0u8;
assert_eq!(zero.trailing_zeros(), 8);

let max = u8::MAX;
assert_eq!(max.trailing_zeros(), 0);
```

## `trailing_ones` for `u8`

```rust
let n = 0b1010111u8;
assert_eq!(n.trailing_ones(), 3);

let zero = 0u8;
assert_eq!(zero.trailing_ones(), 0);

let max = u8::MAX;
assert_eq!(max.trailing_ones(), 8);
```

## `trailing_zeros` for `u16`

```rust
let n = 0b0101000u16;
assert_eq!(n.trailing_zeros(), 3);

let zero = 0u16;
assert_eq!(zero.trailing_zeros(), 16);

let max = u16::MAX;
assert_eq!(max.trailing_zeros(), 0);
```

## `trailing_ones` for `u16`

```rust
let n = 0b1010111u16;
assert_eq!(n.trailing_ones(), 3);

let zero = 0u16;
assert_eq!(zero.trailing_ones(), 0);

let max = u16::MAX;
assert_eq!(max.trailing_ones(), 16);
```

## `trailing_zeros` for `u32`

```rust
let n = 0b0101000u32;
assert_eq!(n.trailing_zeros(), 3);

let zero = 0u32;
assert_eq!(zero.trailing_zeros(), 32);

let max = u32::MAX;
assert_eq!(max.trailing_zeros(), 0);
```

## `trailing_ones` for `u32`

```rust
let n = 0b1010111u32;
assert_eq!(n.trailing_ones(), 3);

let zero = 0u32;
assert_eq!(zero.trailing_ones(), 0);

let max = u32::MAX;
assert_eq!(max.trailing_ones(), 32);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
