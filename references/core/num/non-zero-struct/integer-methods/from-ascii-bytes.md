# `NonZero` integers: `from_ascii_bytes`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_ascii_bytes`

```rust
pub const fn from_ascii_bytes<T>(src: T) -> Result<Self, ParseIntError>
where
    T: AsRef<[u8]>,
```

`impl NonZero<i64>`. Nightly-only: `int_from_ascii`; const is nightly-only: `const_convert`.

Parses a non-zero integer from an ASCII-byte slice with decimal digits.

For the signed types:

[Accepted text: an optional `+` or `-` and digits only](../parsing/from-str-for-i8-and-i16.md#fromstr-for-nonzeroi8).

For the unsigned types:

[Accepted text: an optional `+` and digits only](../parsing/from-str-for-u8-and-u16.md#fromstr-for-nonzerou8).

### Examples

```rust
#![feature(int_from_ascii)]

# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
assert_eq!(NonZero::<i64>::from_ascii_bytes(b"+10"), Ok(NonZero::new(10)?));
# Some(())
# }
```

Trailing space returns error:

```rust
#![feature(int_from_ascii)]

# use std::num::NonZero;
#
assert!(NonZero::<i64>::from_ascii_bytes(b"1 ").is_err());
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
