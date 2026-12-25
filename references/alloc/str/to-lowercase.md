# `str`: `to_lowercase`

```rust
pub fn to_lowercase(&self) -> String
```

`impl str`. Stable since 1.2.0.

Returns the lowercase equivalent of this string slice, as a new [`String`](../string/string-struct/string-struct.md).

'Lowercase' is defined according to the terms of
[Chapter 3 (Conformance)](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G34432)
of the Unicode standard.

Since some characters can expand into multiple characters when changing
the case, this function returns a [`String`](../string/string-struct/string-struct.md) instead of modifying the
parameter in-place.

Unlike [`char::to_lowercase()`](../../core/primitive-types/char-type/letter-case/to-lowercase.md), this method fully handles the context-dependent
casing of Greek sigma. However, like that method, it does not handle locale-specific
casing, like Turkish and Azeri I/ı/İ/i. See its documentation
for more information.

## Examples

Basic usage:

```rust
let s = "HELLO WORLD";

assert_eq!("hello world", s.to_lowercase());
```

Tricky examples, with sigma:

```rust
let sigma = "Σ";

assert_eq!("σ", sigma.to_lowercase());

// but at the end of a word, it's ς, not σ:
let odysseus = "ὈΔΥΣΣΕΎΣ";

assert_eq!("ὀδυσσεύς", odysseus.to_lowercase());

let odysseus_king_of_ithaca = "Ο ΟΔΥΣΣΈΑΣ ΒΑΣΙΛΙΆΣ ΤΗΣ ΙΘΆΚΗΣ";

assert_eq!("ο οδυσσέας βασιλιάς της ιθάκης", odysseus_king_of_ithaca.to_lowercase());
```

Languages without case are not changed:

```rust
let new_year = "农历新年";

assert_eq!(new_year, new_year.to_lowercase());
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L441).
