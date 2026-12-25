# `str`: `word_to_titlecase`

```rust
pub fn word_to_titlecase(&self) -> String
```

`impl str`. Nightly-only: `titlecase`.

Returns the titlecase equivalent of this string slice,
which is assumed to represent a single word,
as a new [`String`](../string/string-struct/string-struct.md).

Essentially, this consists of uppercasing the first cased letter
(with [`char::to_titlecase()`](../../core/primitive-types/char-type/letter-case/to-titlecase.md)), and lowercasing everything that follows.

'Titlecase' is defined according to the terms of
[Chapter 3 (Conformance)](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G34082)
of the Unicode standard.

Since some characters can expand into multiple characters when changing
the case, this function returns a [`String`](../string/string-struct/string-struct.md) instead of modifying the
parameter in-place.

Unlike [`char::to_lowercase()`](../../core/primitive-types/char-type/letter-case/to-lowercase.md), this method fully handles the context-dependent
casing of Greek sigma. However, like that method, it does not handle locale-specific
casing, like Turkish and Azeri I/ı/İ/i. See its documentation
for more information.

This method does not perform any kind of word segmentation.

## Examples

Basic usage:

```rust
#![feature(titlecase)]
let s = "HELLO WORLD";

assert_eq!("Hello world", s.word_to_titlecase());
```

The first *cased* letter is uppercased:

```rust
#![feature(titlecase)]
let the_night_before_christmas = "'twas";

assert_eq!("'Twas", the_night_before_christmas.word_to_titlecase());
```

Languages without case are not changed:

```rust
#![feature(titlecase)]
let new_year = "农历新年";

assert_eq!(new_year, new_year.word_to_titlecase());
```

Georgian uppercase ("Mtavruli") letters are not used in titlecase:

```rust
#![feature(titlecase)]
let georgian = "ერთობაშია";

assert_eq!(georgian, georgian.word_to_titlecase());
```

No word segmentation is performed,
so only the first cased letter in the whole string gets uppercased:

```rust
#![feature(titlecase)]
let blazingly_fast = "ferris and I";

assert_eq!("Ferris and i", blazingly_fast.word_to_titlecase());
```

Tricky examples, with sigma:

```rust
#![feature(titlecase)]
let odysseus = "ὈΔΥΣΣΕΎΣ";

assert_eq!("Ὀδυσσεύς", odysseus.word_to_titlecase());

let odysseus_king_of_ithaca = "Ο ΟΔΥΣΣΈΑΣ ΒΑΣΙΛΙΆΣ ΤΗΣ ΙΘΆΚΗΣ";

assert_eq!("Ο οδυσσέας βασιλιάς της ιθάκης", odysseus_king_of_ithaca.word_to_titlecase());
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L562).
