# `NonZero<u32>` and `NonZero<u64>`: parsing decimal text with `FromStr`

## `FromStr` for `NonZero<u32>`

```rust
impl FromStr for NonZero<u32> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

[Accepted text: an optional `+` and digits only](from-str-for-u8-and-u16.md#fromstr-for-nonzerou8).

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<u32>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<u32>::from_str("1 ").is_err());
```

## `FromStr` for `NonZero<u64>`

```rust
impl FromStr for NonZero<u64> {
    fn from_str(src: &str) -> Result<Self, Self::Err>;
}
```

Stable since 1.35.0; const is nightly-only: `const_convert`.

Parses a non-zero integer from a string slice with decimal digits.

[Accepted text: an optional `+` and digits only](from-str-for-u8-and-u16.md#fromstr-for-nonzerou8).

### Examples

```rust
use std::num::NonZero;
use std::str::FromStr;

assert_eq!(NonZero::<u64>::from_str("+10"), Ok(NonZero::new(10).unwrap()));
```

Trailing space returns error:

```rust
use std::num::NonZero;
use std::str::FromStr;

assert!(NonZero::<u64>::from_str("1 ").is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2483).
