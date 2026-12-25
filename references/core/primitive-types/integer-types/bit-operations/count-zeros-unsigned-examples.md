# Integer types: examples of `count_zeros` for `u8`, `u16`, `u32` and `u128`

## `count_zeros` for `u8`

```rust
let zero = 0u8;
assert_eq!(zero.count_zeros(), 8);

let max = u8::MAX;
assert_eq!(max.count_zeros(), 0);
```

## `count_zeros` for `u8`

```rust
let small = 1;
assert_eq!(u8::count_zeros(small), 7);
```

## `count_zeros` for `u16`

```rust
let zero = 0u16;
assert_eq!(zero.count_zeros(), 16);

let max = u16::MAX;
assert_eq!(max.count_zeros(), 0);
```

## `count_zeros` for `u16`

```rust
let small = 1;
assert_eq!(u16::count_zeros(small), 15);
```

## `count_zeros` for `u32`

```rust
let zero = 0u32;
assert_eq!(zero.count_zeros(), 32);

let max = u32::MAX;
assert_eq!(max.count_zeros(), 0);
```

## `count_zeros` for `u32`

```rust
let small = 1;
assert_eq!(u32::count_zeros(small), 31);
```

## `count_zeros` for `u128`

```rust
let zero = 0u128;
assert_eq!(zero.count_zeros(), 128);

let max = u128::MAX;
assert_eq!(max.count_zeros(), 0);
```

## `count_zeros` for `u128`

```rust
let small = 1;
assert_eq!(u128::count_zeros(small), 127);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
