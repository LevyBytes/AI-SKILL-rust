# `NonZero` integers: parsing a string in a chosen base with `from_str_radix`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
pub const fn from_str_radix(src: &str, radix: u32) -> Result<Self, ParseIntError>
```

`impl NonZero<i64>`. Stable since 1.98.0; const since 1.98.0.

Parses a non-zero integer from a string slice with digits in a given base.

For the signed types:

The string is expected to be an optional
 `+` or `-` 
sign followed by only digits. Leading and trailing non-digit characters (including
whitespace) represent an error. Underscores (which are accepted in Rust literals)
also represent an error.

For the unsigned types:

The string is expected to be an optional
 `+` 
sign followed by only digits. Leading and trailing non-digit characters (including
whitespace) represent an error. Underscores (which are accepted in Rust literals)
also represent an error.

For all these types:

Digits are a subset of these characters, depending on `radix`:

- `0-9`
- `a-z`
- `A-Z`

## Panics

This method panics if `radix` is not in the range from 2 to 36.

## Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::<i64>::from_str_radix("A", 16), Ok(NonZero::new(10)?));
# Some(())
# }
```

Trailing space returns error:

```rust
# use std::num::NonZero;
#
assert!(NonZero::<i64>::from_str_radix("1 ", 10).is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
