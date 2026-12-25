# Integer types: examples of `MIN` for `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

## `MIN` for `i8`

```rust
assert_eq!(i8::MIN, -128);
```

## `MIN` for `i16`

```rust
assert_eq!(i16::MIN, -32768);
```

## `MIN` for `i32`

```rust
assert_eq!(i32::MIN, -2147483648);
```

## `MIN` for `i64` and `isize`

```rust
assert_eq!(i64::MIN, -9223372036854775808);
```

## `MIN` for `i128`

```rust
assert_eq!(i128::MIN, -170141183460469231731687303715884105728);
```

## `MIN` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`

```rust
assert_eq!(u64::MIN, 0);
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
