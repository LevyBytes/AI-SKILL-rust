# `OsStr`: `make_ascii_lowercase` and `make_ascii_uppercase`

## `make_ascii_lowercase`

```rust
pub fn make_ascii_lowercase(&mut self)
```

`impl OsStr`. Stable since 1.53.0.

Converts this string to its ASCII lower case equivalent in-place.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To return a new lowercased value without modifying the existing one, use
[`OsStr::to_ascii_lowercase`](to-ascii-lowercase-and-uppercase.md#to_ascii_lowercase).

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::from("GRÜßE, JÜRGEN ❤");

s.make_ascii_lowercase();

assert_eq!("grÜße, jÜrgen ❤", s);
```

## `make_ascii_uppercase`

```rust
pub fn make_ascii_uppercase(&mut self)
```

`impl OsStr`. Stable since 1.53.0.

Converts this string to its ASCII upper case equivalent in-place.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To return a new uppercased value without modifying the existing one, use
[`OsStr::to_ascii_uppercase`](to-ascii-lowercase-and-uppercase.md#to_ascii_uppercase).

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::from("Grüße, Jürgen ❤");

s.make_ascii_uppercase();

assert_eq!("GRüßE, JüRGEN ❤", s);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1197).
