# Integer types: `FromStr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `FromStr`

```rust
impl FromStr for i64 {
    fn from_str(src: &str) -> Result<i64, ParseIntError>;
}
```

Stable since 1.0.0; const is nightly-only: `const_convert`.

Parses an integer from a string slice with decimal digits.

For the signed types:

[Accepted text: an optional `+` or `-` and digits only](../../../num/non-zero-struct/parsing/from-str-for-i8-and-i16.md#fromstr-for-nonzeroi8).

For the unsigned types:

[Accepted text: an optional `+` and digits only](../../../num/non-zero-struct/parsing/from-str-for-u8-and-u16.md#fromstr-for-nonzerou8).

### See also

For parsing numbers in other bases, such as binary or hexadecimal,
see [`from_str_radix`](from-str-radix.md#from_str_radix).

### Examples

```rust
use std::str::FromStr;

assert_eq!(i64::from_str("+10"), Ok(10));
```

Trailing space returns error:

```rust
# use std::str::FromStr;
#
assert!(i64::from_str("1 ").is_err());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1884).
