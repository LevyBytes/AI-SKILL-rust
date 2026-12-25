# Integer types: examples of `strict_div_euclid` for `i8`, `i16`, `i32` and `i128`

## `strict_div_euclid` for `i8`

```rust
assert_eq!((i8::MIN + 1).strict_div_euclid(-1), 127);
```

## `strict_div_euclid` for `i16`

```rust
assert_eq!((i16::MIN + 1).strict_div_euclid(-1), 32767);
```

## `strict_div_euclid` for `i32`

```rust
assert_eq!((i32::MIN + 1).strict_div_euclid(-1), 2147483647);
```

## `strict_div_euclid` for `i128`

```rust
assert_eq!((i128::MIN + 1).strict_div_euclid(-1), 170141183460469231731687303715884105727);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
