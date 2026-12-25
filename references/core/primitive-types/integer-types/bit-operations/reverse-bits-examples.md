# Integer types: examples of `reverse_bits` for `i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32` and `u128`

## Examples for `i8` and `u8`

```rust
let n = 0x12i8;
let m = n.reverse_bits();

assert_eq!(m, 0x48);
assert_eq!(0, 0i8.reverse_bits());
```

## Examples for `i16` and `u16`

```rust
let n = 0x1234i16;
let m = n.reverse_bits();

assert_eq!(m, 0x2c48);
assert_eq!(0, 0i16.reverse_bits());
```

## Examples for `i32` and `u32`

```rust
let n = 0x12345678i32;
let m = n.reverse_bits();

assert_eq!(m, 0x1e6a2c48);
assert_eq!(0, 0i32.reverse_bits());
```

## Examples for `i128` and `u128`

```rust
let n = 0x12345678901234567890123456789012i128;
let m = n.reverse_bits();

assert_eq!(m, 0x48091e6a2c48091e6a2c48091e6a2c48);
assert_eq!(0, 0i128.reverse_bits());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
