# `str`: `to_uppercase`

```rust
pub fn to_uppercase(&self) -> String
```

`impl str`. Stable since 1.2.0.

Returns the uppercase equivalent of this string slice, as a new [`String`](../string/string-struct/string-struct.md).

'Uppercase' is defined according to the terms of
[Chapter 3 (Conformance)](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G34431)
of the Unicode standard.

Since some characters can expand into multiple characters when changing
the case, this function returns a [`String`](../string/string-struct/string-struct.md) instead of modifying the
parameter in-place.

Like [`char::to_uppercase()`](../../core/primitive-types/char-type/letter-case/to-uppercase.md) this method does not handle language-specific
casing, like Turkish and Azeri I/ı/İ/i. See that method's documentation
for more information.

## Examples

Basic usage:

```rust
let s = "hello world";

assert_eq!("HELLO WORLD", s.to_uppercase());
```

Scripts without case are not changed:

```rust
let new_year = "农历新年";

assert_eq!(new_year, new_year.to_uppercase());
```

One character can become multiple:

```rust
let s = "tschüß";

assert_eq!("TSCHÜSS", s.to_uppercase());
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L656).
