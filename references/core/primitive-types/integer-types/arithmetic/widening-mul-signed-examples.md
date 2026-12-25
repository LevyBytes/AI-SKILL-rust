# Integer types: examples of `widening_mul` for `i8`, `i16` and `i32`

## `widening_mul` for `i8`

```rust
#![feature(widening_mul)]

assert_eq!(i8::MAX.widening_mul(0_i8), 0);
assert_eq!(i8::MAX.widening_mul(i8::MAX), i8::MAX as i16 * i8::MAX as i16);
```

## `widening_mul` for `i16`

```rust
#![feature(widening_mul)]

assert_eq!(i16::MAX.widening_mul(0_i16), 0);
assert_eq!(i16::MAX.widening_mul(i16::MAX), i16::MAX as i32 * i16::MAX as i32);
```

## `widening_mul` for `i32`

```rust
#![feature(widening_mul)]

assert_eq!(i32::MAX.widening_mul(0_i32), 0);
assert_eq!(i32::MAX.widening_mul(i32::MAX), i32::MAX as i64 * i32::MAX as i64);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L404).
