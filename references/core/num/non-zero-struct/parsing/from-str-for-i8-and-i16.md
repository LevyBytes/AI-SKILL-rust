# `NonZero<i8>` and `NonZero<i16>`: parsing decimal text with `FromStr`

## `FromStr` for `NonZero<i8>`

```rust
impl FromStr for NonZero<i8> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

The characters are expected to be an optional
 `+` or `-` 
sign followed by only digits. Leading and trailing non-digit characters (including
whitespace) represent an error. Underscores (which are accepted in Rust literals)
also represent an error.

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<i8>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<i8>::from_str("1 ").is_err());
```

## `FromStr` for `NonZero<i16>`

```rust
impl FromStr for NonZero<i16> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

The characters are expected to be an optional
 `+` or `-` 
sign followed by only digits. Leading and trailing non-digit characters (including
whitespace) represent an error. Underscores (which are accepted in Rust literals)
also represent an error.

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<i16>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<i16>::from_str("1 ").is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
