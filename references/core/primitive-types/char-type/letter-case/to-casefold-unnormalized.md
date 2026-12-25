# `char`: `to_casefold_unnormalized`

```rust
#[must_use = "this returns the case-folded character as a new iterator, without modifying the original"]
pub fn to_casefold_unnormalized(self) -> ToCasefold
```

`impl char`. Nightly-only: `casefold`.

Returns an iterator that yields the case folding of this `char` as one or more
`char`s.

Case folding is meant to be used when performing case-insensitive string comparisons.
Case-folded strings should not usually be exposed directly to users. For most,
but not all, characters, the casefold mapping is identical to the lowercase one.

This iterator yields the `char`(s) in the common or full case folding for this `char`,
as given by the [Unicode Character Database](https://www.unicode.org/reports/tr44/) [`CaseFolding.txt`](https://www.unicode.org/Public/UCD/latest/ucd/CaseFolding.txt).
The maximum number of `char`s in a case folding is 3.

No [normalization](https://www.unicode.org/faq/normalization.html) (e.g. NFC) is performed, so visually and semantically identical characters
might still casefold differently. For example, `'ά'` (U+03AC GREEK SMALL LETTER ALPHA WITH TONOS)
is considered distinct from `'ά'` (U+1F71 GREEK SMALL LETTER ALPHA WITH OXIA),
even though Unicode considers them canonically equivalent.

In addition, this method is independent of language/locale,
so the special behavior of I/ı/İ/i in Turkish and Azeri is not handled.

In the [Unicode Standard](https://www.unicode.org/versions/latest/), Chapter 4 (Character Properties) discusses case folding in
general and Chapter 3 (Conformance) discusses the default algorithm for case folding.

## Examples

The German sharp S `'ß'` (U+DF) is a single Unicode code point
that casefolds to `"ss"`. Its uppercase variant '`ẞ`' (U+1E9E)
has the same case-folding.

As an iterator:

```rust
#![feature(casefold)]
assert!('ß'.to_casefold_unnormalized().eq(['s', 's']));
assert!('ẞ'.to_casefold_unnormalized().eq(['s', 's']));
```

Using [`to_string`](../../../../alloc/string/to-string-trait.md#to_string):

```rust
#![feature(casefold)]
assert_eq!('ß'.to_casefold_unnormalized().to_string(), "ss");
assert_eq!('ẞ'.to_casefold_unnormalized().to_string(), "ss");
```

No [normalization](https://www.unicode.org/faq/normalization.html) is performed:

```rust
#![feature(casefold)]
// These two characters are visually and semantically identical;
// Unicode considers them to be canonically equivalent.
let alpha_tonos = 'ά';
let alpha_oxia = 'ά';

// However, they are different codepoints:
assert_eq!(alpha_tonos, '\u{03AC}');
assert_eq!(alpha_oxia, '\u{1F71}');

// Their case-foldings are likewise unequal:
assert!(alpha_tonos.to_casefold_unnormalized().eq(['\u{03AC}']));
assert!(alpha_oxia.to_casefold_unnormalized().eq(['\u{1F71}']));
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1818).
