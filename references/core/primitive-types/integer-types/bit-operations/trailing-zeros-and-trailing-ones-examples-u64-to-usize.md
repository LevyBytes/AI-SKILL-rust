# Integer types: examples of `trailing_zeros` and `trailing_ones` for `u64`, `u128` and `usize`

## `trailing_zeros` for `u64` and `usize`

```rust
let n = 0b0101000u64;
assert_eq!(n.trailing_zeros(), 3);

let zero = 0u64;
assert_eq!(zero.trailing_zeros(), 64);

let max = u64::MAX;
assert_eq!(max.trailing_zeros(), 0);
```

## `trailing_ones` for `u64` and `usize`

```rust
let n = 0b1010111u64;
assert_eq!(n.trailing_ones(), 3);

let zero = 0u64;
assert_eq!(zero.trailing_ones(), 0);

let max = u64::MAX;
assert_eq!(max.trailing_ones(), 64);
```

## `trailing_zeros` for `u128`

```rust
let n = 0b0101000u128;
assert_eq!(n.trailing_zeros(), 3);

let zero = 0u128;
assert_eq!(zero.trailing_zeros(), 128);

let max = u128::MAX;
assert_eq!(max.trailing_zeros(), 0);
```

## `trailing_ones` for `u128`

```rust
let n = 0b1010111u128;
assert_eq!(n.trailing_ones(), 3);

let zero = 0u128;
assert_eq!(zero.trailing_ones(), 0);

let max = u128::MAX;
assert_eq!(max.trailing_ones(), 128);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
