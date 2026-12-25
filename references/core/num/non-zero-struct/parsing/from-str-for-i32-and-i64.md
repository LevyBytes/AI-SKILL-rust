# `NonZero<i32>` and `NonZero<i64>`: parsing decimal text with `FromStr`

## `FromStr` for `NonZero<i32>`

```rust
impl FromStr for NonZero<i32> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

[Accepted text: an optional `+` or `-` and digits only](from-str-for-i8-and-i16.md#fromstr-for-nonzeroi8).

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<i32>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<i32>::from_str("1 ").is_err());
```

## `FromStr` for `NonZero<i64>`

```rust
impl FromStr for NonZero<i64> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

[Accepted text: an optional `+` or `-` and digits only](from-str-for-i8-and-i16.md#fromstr-for-nonzeroi8).

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<i64>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<i64>::from_str("1 ").is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2582).
