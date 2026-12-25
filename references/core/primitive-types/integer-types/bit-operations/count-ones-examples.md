# Integer types: examples of `count_ones` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `count_ones` for `u8`

```rust
let n = 0b01001100u8;
assert_eq!(n.count_ones(), 3);

let max = u8::MAX;
assert_eq!(max.count_ones(), 8);

let zero = 0u8;
assert_eq!(zero.count_ones(), 0);
```

## `count_ones` for `u16`

```rust
let n = 0b01001100u16;
assert_eq!(n.count_ones(), 3);

let max = u16::MAX;
assert_eq!(max.count_ones(), 16);

let zero = 0u16;
assert_eq!(zero.count_ones(), 0);
```

## `count_ones` for `u32`

```rust
let n = 0b01001100u32;
assert_eq!(n.count_ones(), 3);

let max = u32::MAX;
assert_eq!(max.count_ones(), 32);

let zero = 0u32;
assert_eq!(zero.count_ones(), 0);
```

## `count_ones` for `u64` and `usize`

```rust
let n = 0b01001100u64;
assert_eq!(n.count_ones(), 3);

let max = u64::MAX;
assert_eq!(max.count_ones(), 64);

let zero = 0u64;
assert_eq!(zero.count_ones(), 0);
```

## `count_ones` for `u128`

```rust
let n = 0b01001100u128;
assert_eq!(n.count_ones(), 3);

let max = u128::MAX;
assert_eq!(max.count_ones(), 128);

let zero = 0u128;
assert_eq!(zero.count_ones(), 0);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
