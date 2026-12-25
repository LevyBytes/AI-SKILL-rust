# `char`: `is_cased`, `is_titlecase` and `case`

## `is_cased`

```rust
#[must_use]
pub fn is_cased(self) -> bool
```

`impl char`. Nightly-only: `titlecase`.

Returns `true` if this `char` has the `Cased` property.
A character is cased if and only if it is uppercase, lowercase, or titlecase.

`Cased` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G44595) in Chapter 3 (Character Properties) of the Unicode Standard and
[specified](https://www.unicode.org/reports/tr44/#Cased) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).

### Examples

Basic usage:

```rust
#![feature(titlecase)]
assert!('A'.is_cased());
assert!('a'.is_cased());
assert!(!'京'.is_cased());
```

## `case`

```rust
#[must_use]
pub fn case(self) -> Option<CharCase>
```

`impl char`. Nightly-only: `titlecase`.

Returns the case of this character:
[`Some(CharCase::Upper)`](../../../char/char-case-enum.md) if [`self.is_uppercase()`](is-lowercase-and-is-uppercase.md#is_uppercase),
[`Some(CharCase::Lower)`](../../../char/char-case-enum.md) if [`self.is_lowercase()`](is-lowercase-and-is-uppercase.md#is_lowercase),
[`Some(CharCase::Title)`](../../../char/char-case-enum.md) if [`self.is_titlecase()`](#is_titlecase), and
`None` if [`!self.is_cased()`](#is_cased).

### Examples

```rust
#![feature(titlecase)]
use core::char::CharCase;
assert_eq!('a'.case(), Some(CharCase::Lower));
assert_eq!('δ'.case(), Some(CharCase::Lower));
assert_eq!('A'.case(), Some(CharCase::Upper));
assert_eq!('Δ'.case(), Some(CharCase::Upper));
assert_eq!('ǅ'.case(), Some(CharCase::Title));
assert_eq!('中'.case(), None);
```

## `is_titlecase`

```rust
#[must_use]
pub fn is_titlecase(self) -> bool
```

`impl char`. Nightly-only: `titlecase`.

Returns `true` if this `char` is in the general category for titlecase letters.
Conceptually, these characters consist of an uppercase portion followed by a lowercase portion.

Titlecase letters (code points with the general category of `Lt`) are [described](https://www.unicode.org/versions/latest/core-spec/chapter-4/#G124722) in Chapter 4
(Character Properties) of the Unicode Standard, and [specified](https://www.unicode.org/reports/tr44/#GC_Values_Table) in the Unicode Character
Database [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt).

### Examples

Basic usage:

```rust
#![feature(titlecase)]
assert!('ǅ'.is_titlecase());
assert!('ῼ'.is_titlecase());
assert!(!'D'.is_titlecase());
assert!(!'z'.is_titlecase());
assert!(!'中'.is_titlecase());
assert!(!' '.is_titlecase());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L829).
