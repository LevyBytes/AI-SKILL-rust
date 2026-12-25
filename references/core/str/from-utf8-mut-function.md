# `std::str::from_utf8_mut` function

```rust
pub const fn from_utf8_mut(v: &mut [u8]) -> Result<&mut str, Utf8Error>
```

`std::str::from_utf8_mut`, also `core::str::from_utf8_mut`. Stable since 1.20.0; const since 1.87.0.

Converts a mutable slice of bytes to a mutable string slice.

This is an alias to [`str::from_utf8_mut`](../primitive-types/str-type/utf8-and-bytes/from-utf8-mut.md).

## Examples

Basic usage:

```rust
use std::str;

// "Hello, Rust!" as a mutable vector
let mut hellorust = vec![72, 101, 108, 108, 111, 44, 32, 82, 117, 115, 116, 33];

// As we know these bytes are valid, we can use `unwrap()`
let outstr = str::from_utf8_mut(&mut hellorust).unwrap();

assert_eq!("Hello, Rust!", outstr);
```

Incorrect bytes:

```rust
use std::str;

// Some invalid bytes in a mutable vector
let mut invalid = vec![128, 223];

assert!(str::from_utf8_mut(&mut invalid).is_err());
```

See the docs for [`Utf8Error`](utf8-error-struct.md) for more details on the kinds of
errors that can be returned.

Source: [`converts.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/converts.rs#L135).
