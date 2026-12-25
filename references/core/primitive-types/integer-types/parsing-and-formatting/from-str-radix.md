# Integer types: `from_str_radix`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_str_radix`

```rust
pub const fn from_str_radix(src: &str, radix: u32) -> Result<i64, ParseIntError>
```

`impl i64`. Stable since 1.0.0; const since 1.82.0.

Parses an integer from a string slice with digits in a given base.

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

* `0-9`
* `a-z`
* `A-Z`

### Panics

This function panics if `radix` is not in the range from 2 to 36.

### See also

If the string to be parsed is in base 10 (decimal),
`from_str` or [`str::parse`](../../str-type/parse.md) can also be used.

### Examples

```rust
assert_eq!(i64::from_str_radix("A", 16), Ok(10));
```

Trailing space returns error:

```rust
assert!(i64::from_str_radix("1 ", 10).is_err());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1884).
