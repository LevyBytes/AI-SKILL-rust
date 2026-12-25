# `OsStr`: `to_ascii_lowercase` and `to_ascii_uppercase`

## `to_ascii_lowercase`

```rust
#[must_use = "to lowercase the value in-place, use `make_ascii_lowercase`"]
pub fn to_ascii_lowercase(&self) -> OsString
```

`impl OsStr`. Stable since 1.53.0.

Returns a copy of this string where each character is mapped to its
ASCII lower case equivalent.

ASCII letters 'A' to 'Z' are mapped to 'a' to 'z',
but non-ASCII letters are unchanged.

To lowercase the value in-place, use [`OsStr::make_ascii_lowercase`](make-ascii-lowercase-and-uppercase.md#make_ascii_lowercase).

### Examples

```rust
use std::ffi::OsString;
let s = OsString::from("Grüße, Jürgen ❤");

assert_eq!("grüße, jürgen ❤", s.to_ascii_lowercase());
```

## `to_ascii_uppercase`

```rust
#[must_use = "to uppercase the value in-place, use `make_ascii_uppercase`"]
pub fn to_ascii_uppercase(&self) -> OsString
```

`impl OsStr`. Stable since 1.53.0.

Returns a copy of this string where each character is mapped to its
ASCII upper case equivalent.

ASCII letters 'a' to 'z' are mapped to 'A' to 'Z',
but non-ASCII letters are unchanged.

To uppercase the value in-place, use [`OsStr::make_ascii_uppercase`](make-ascii-lowercase-and-uppercase.md#make_ascii_uppercase).

### Examples

```rust
use std::ffi::OsString;
let s = OsString::from("Grüße, Jürgen ❤");

assert_eq!("GRüßE, JüRGEN ❤", s.to_ascii_uppercase());
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1244).
