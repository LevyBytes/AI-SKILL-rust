# `char`: `is_alphabetic`, `is_numeric` and `is_alphanumeric`

## `is_alphabetic`

```rust
#[must_use]
pub fn is_alphabetic(self) -> bool
```

`impl char`. Stable since 1.0.0.

Returns `true` if this `char` has the `Alphabetic` property.

`Alphabetic` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-4/#G32524) in Chapter 4 (Character Properties) of the Unicode Standard, and
[specified](https://www.unicode.org/reports/tr44/#Alphabetic) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).

### Examples

Basic usage:

```rust
assert!('a'.is_alphabetic());
assert!('京'.is_alphabetic());

let c = '💝';
// love is many things, but it is not alphabetic
assert!(!c.is_alphabetic());
```

## `is_numeric`

```rust
#[must_use]
pub fn is_numeric(self) -> bool
```

`impl char`. Stable since 1.0.0.

Returns `true` if this `char` has one of the general categories for numbers.

The general categories for numbers (`Nd` for decimal digits, `Nl` for letter-like numeric
characters, and `No` for other numeric characters) are [specified](https://www.unicode.org/reports/tr44/#GC_Values_Table) in the Unicode Character
Database [`UnicodeData.txt`](https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt).

This method doesn't cover everything that could be considered a number, e.g. ideographic numbers like '三'.
If you want everything including characters with overlapping purposes, then you might want to use
a Unicode or language-processing library that exposes the appropriate character properties
(e.g. [`Numeric_Type`](https://www.unicode.org/reports/tr44/#Numeric_Type)) instead of looking at the Unicode categories.

If you want to parse ASCII decimal digits (0-9) or ASCII base-N, use
`is_ascii_digit` or `is_digit` instead.

### Examples

Basic usage:

```rust
assert!('٣'.is_numeric());
assert!('7'.is_numeric());
assert!('৬'.is_numeric());
assert!('¾'.is_numeric());
assert!('①'.is_numeric());
assert!(!'K'.is_numeric());
assert!(!'و'.is_numeric());
assert!(!'藏'.is_numeric());
assert!(!'三'.is_numeric());
```

## `is_alphanumeric`

```rust
#[must_use]
pub fn is_alphanumeric(self) -> bool
```

`impl char`. Stable since 1.0.0.

Returns `true` if this `char` satisfies either [`is_alphabetic()`](#is_alphabetic) or [`is_numeric()`](#is_numeric).

### Examples

Basic usage:

```rust
assert!('٣'.is_alphanumeric());
assert!('7'.is_alphanumeric());
assert!('৬'.is_alphanumeric());
assert!('¾'.is_alphanumeric());
assert!('①'.is_alphanumeric());
assert!('K'.is_alphanumeric());
assert!('و'.is_alphanumeric());
assert!('藏'.is_alphanumeric());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L798).
