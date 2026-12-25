# `std::string::IntoChars` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IntoChars { /* private fields */ }
```

`std::string::IntoChars`, also `alloc::string::IntoChars`. Nightly-only: `string_into_chars`.

An iterator over the [`char`](../../core/primitive-types/char-type/char-type.md)s of a string.

This struct is created by the [`into_chars`](string-struct/conversions/into-chars.md) method on [`String`](string-struct/string-struct.md).
See its documentation for more.

## `as_str`

```rust
#[must_use]
pub fn as_str(&self) -> &str
```

`impl IntoChars`. Nightly-only: `string_into_chars`.

Views the underlying data as a subslice of the original data.

### Examples

```rust
#![feature(string_into_chars)]

let mut chars = String::from("abc").into_chars();

assert_eq!(chars.as_str(), "abc");
chars.next();
assert_eq!(chars.as_str(), "bc");
chars.next();
chars.next();
assert_eq!(chars.as_str(), "");
```

## `into_string`

```rust
pub fn into_string(self) -> String
```

`impl IntoChars`. Nightly-only: `string_into_chars`.

Consumes the `IntoChars`, returning the remaining string.

### Examples

```rust
#![feature(string_into_chars)]

let chars = String::from("abc").into_chars();
assert_eq!(chars.into_string(), "abc");

let mut chars = String::from("def").into_chars();
chars.next();
assert_eq!(chars.into_string(), "ef");
```

## Trait implementations

```rust
impl Clone for IntoChars
impl Debug for IntoChars
impl Iterator for IntoChars
impl DoubleEndedIterator for IntoChars
impl FusedIterator for IntoChars
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L3442).
