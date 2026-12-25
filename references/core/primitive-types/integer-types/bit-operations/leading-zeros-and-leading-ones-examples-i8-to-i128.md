# Integer types: examples of `leading_ones` for `i8`, `i16`, `i32` and `i128`

## `leading_ones` for `i8`

```rust
let n = -1i8;

assert_eq!(n.leading_ones(), 8);
```

## `leading_ones` for `i16`

```rust
let n = -1i16;

assert_eq!(n.leading_ones(), 16);
```

## `leading_ones` for `i32`

```rust
let n = -1i32;

assert_eq!(n.leading_ones(), 32);
```

## `leading_ones` for `i128`

```rust
let n = -1i128;

assert_eq!(n.leading_ones(), 128);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
