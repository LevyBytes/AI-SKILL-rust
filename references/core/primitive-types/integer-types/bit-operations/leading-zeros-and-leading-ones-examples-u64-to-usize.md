# Integer types: examples of `leading_zeros` and `leading_ones` for `u64`, `u128` and `usize`

## `leading_zeros` for `u64` and `usize`

```rust
let n = u64::MAX >> 2;
assert_eq!(n.leading_zeros(), 2);

let zero = 0u64;
assert_eq!(zero.leading_zeros(), 64);

let max = u64::MAX;
assert_eq!(max.leading_zeros(), 0);
```

## `leading_ones` for `u64` and `usize`

```rust
let n = !(u64::MAX >> 2);
assert_eq!(n.leading_ones(), 2);

let zero = 0u64;
assert_eq!(zero.leading_ones(), 0);

let max = u64::MAX;
assert_eq!(max.leading_ones(), 64);
```

## `leading_zeros` for `u128`

```rust
let n = u128::MAX >> 2;
assert_eq!(n.leading_zeros(), 2);

let zero = 0u128;
assert_eq!(zero.leading_zeros(), 128);

let max = u128::MAX;
assert_eq!(max.leading_zeros(), 0);
```

## `leading_ones` for `u128`

```rust
let n = !(u128::MAX >> 2);
assert_eq!(n.leading_ones(), 2);

let zero = 0u128;
assert_eq!(zero.leading_ones(), 0);

let max = u128::MAX;
assert_eq!(max.leading_ones(), 128);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
