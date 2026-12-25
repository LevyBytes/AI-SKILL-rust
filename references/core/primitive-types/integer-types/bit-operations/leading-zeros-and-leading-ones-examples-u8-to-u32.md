# Integer types: examples of `leading_zeros` and `leading_ones` for `u8`, `u16` and `u32`

## `leading_zeros` for `u8`

```rust
let n = u8::MAX >> 2;
assert_eq!(n.leading_zeros(), 2);

let zero = 0u8;
assert_eq!(zero.leading_zeros(), 8);

let max = u8::MAX;
assert_eq!(max.leading_zeros(), 0);
```

## `leading_ones` for `u8`

```rust
let n = !(u8::MAX >> 2);
assert_eq!(n.leading_ones(), 2);

let zero = 0u8;
assert_eq!(zero.leading_ones(), 0);

let max = u8::MAX;
assert_eq!(max.leading_ones(), 8);
```

## `leading_zeros` for `u16`

```rust
let n = u16::MAX >> 2;
assert_eq!(n.leading_zeros(), 2);

let zero = 0u16;
assert_eq!(zero.leading_zeros(), 16);

let max = u16::MAX;
assert_eq!(max.leading_zeros(), 0);
```

## `leading_ones` for `u16`

```rust
let n = !(u16::MAX >> 2);
assert_eq!(n.leading_ones(), 2);

let zero = 0u16;
assert_eq!(zero.leading_ones(), 0);

let max = u16::MAX;
assert_eq!(max.leading_ones(), 16);
```

## `leading_zeros` for `u32`

```rust
let n = u32::MAX >> 2;
assert_eq!(n.leading_zeros(), 2);

let zero = 0u32;
assert_eq!(zero.leading_zeros(), 32);

let max = u32::MAX;
assert_eq!(max.leading_zeros(), 0);
```

## `leading_ones` for `u32`

```rust
let n = !(u32::MAX >> 2);
assert_eq!(n.leading_ones(), 2);

let zero = 0u32;
assert_eq!(zero.leading_ones(), 0);

let max = u32::MAX;
assert_eq!(max.leading_ones(), 32);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
