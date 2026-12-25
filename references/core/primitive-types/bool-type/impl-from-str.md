# `bool`: parsing with `FromStr`

```rust
impl FromStr for bool {
    fn from_str(s: &str) -> Result<bool, ParseBoolError>;
}
```

Stable since 1.0.0.

Parse a `bool` from a string.

The only accepted values are `"true"` and `"false"`. Any other input
will return an error.

## Examples

```rust
use std::str::FromStr;

assert_eq!(FromStr::from_str("true"), Ok(true));
assert_eq!(FromStr::from_str("false"), Ok(false));
assert!(<bool as FromStr>::from_str("not even a boolean").is_err());
```

Note, in many cases, the `.parse()` method on `str` is more proper.

```rust
assert_eq!("true".parse(), Ok(true));
assert_eq!("false".parse(), Ok(false));
assert!("not even a boolean".parse::<bool>().is_err());
```

Source: [`traits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/traits.rs#L899).
