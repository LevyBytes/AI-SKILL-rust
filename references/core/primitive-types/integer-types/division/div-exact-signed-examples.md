# Integer types: examples of `div_exact` for `i8`, `i16`, `i32` and `i128`

## `div_exact` for `i8`

```rust
#![feature(exact_div)]
assert_eq!(64i8.div_exact(2), Some(32));
assert_eq!(64i8.div_exact(32), Some(2));
assert_eq!((i8::MIN + 1).div_exact(-1), Some(127));
assert_eq!(65i8.div_exact(2), None);
```

## `div_exact` for `i16`

```rust
#![feature(exact_div)]
assert_eq!(64i16.div_exact(2), Some(32));
assert_eq!(64i16.div_exact(32), Some(2));
assert_eq!((i16::MIN + 1).div_exact(-1), Some(32767));
assert_eq!(65i16.div_exact(2), None);
```

## `div_exact` for `i32`

```rust
#![feature(exact_div)]
assert_eq!(64i32.div_exact(2), Some(32));
assert_eq!(64i32.div_exact(32), Some(2));
assert_eq!((i32::MIN + 1).div_exact(-1), Some(2147483647));
assert_eq!(65i32.div_exact(2), None);
```

## `div_exact` for `i128`

```rust
#![feature(exact_div)]
assert_eq!(64i128.div_exact(2), Some(32));
assert_eq!(64i128.div_exact(32), Some(2));
assert_eq!((i128::MIN + 1).div_exact(-1), Some(170141183460469231731687303715884105727));
assert_eq!(65i128.div_exact(2), None);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
