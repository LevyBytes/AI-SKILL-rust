# `NonZero<i128>` and `NonZero<isize>`: parsing decimal text with `FromStr`

## `FromStr` for `NonZero<i128>`

```rust
impl FromStr for NonZero<i128> {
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

assert_eq!(NonZero::<i128>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<i128>::from_str("1 ").is_err());
```

## `FromStr` for `NonZero<isize>`

```rust
impl FromStr for NonZero<isize> {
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

assert_eq!(NonZero::<isize>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<isize>::from_str("1 ").is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2606).
