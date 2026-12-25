# `NonZero` integers: `from_ascii_bytes_radix`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_ascii_bytes_radix`

```rust
pub const fn from_ascii_bytes_radix<T>(src: T, radix: u32) -> Result<Self, ParseIntError>
where
    T: AsRef<[u8]>,
```

`impl NonZero<i64>`. Nightly-only: `int_from_ascii`; const is nightly-only: `const_convert`.

Parses a non-zero integer from an ASCII-byte slice with digits in a given base.

For the signed types:

[Accepted text: an optional `+` or `-` and digits only](../parsing/from-str-for-i8-and-i16.md#fromstr-for-nonzeroi8).

For the unsigned types:

[Accepted text: an optional `+` and digits only](../parsing/from-str-for-u8-and-u16.md#fromstr-for-nonzerou8).

For all these types:

Digits are a subset of these characters, depending on `radix`:

- `0-9`
- `a-z`
- `A-Z`

### Panics

This method panics if `radix` is not in the range from 2 to 36.

### Examples

```rust
#![feature(int_from_ascii)]

# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::<i64>::from_ascii_bytes_radix(b"A", 16), Ok(NonZero::new(10)?));
# Some(())
# }
```

Trailing space returns error:

```rust
#![feature(int_from_ascii)]

# use std::num::NonZero;
#
assert!(NonZero::<i64>::from_ascii_bytes_radix(b"1 ", 10).is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
