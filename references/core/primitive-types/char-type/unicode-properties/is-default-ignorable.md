# `char`: `is_default_ignorable`

```rust
#[must_use]
pub fn is_default_ignorable(self) -> bool
```

`impl char`. Nightly-only: `default_ignorable`.

Returns `true` if this `char` has the `Default_Ignorable_Code_Point` property.
These characters [should be displayed as invisible in fallback rendering](https://www.unicode.org/faq/unsup_char#3).

`Default_Ignorable_Code_Point` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-5/#G40120) in Chapter 5 (Implementation Guidelines) of the Unicode Standard,
and [specified](https://www.unicode.org/reports/tr44/#Default_Ignorable_Code_Point) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).

## Examples

Basic usage:

```rust
#![feature(default_ignorable)]
assert!('\u{AD}'.is_default_ignorable()); // SOFT HYPHEN
assert!('\u{115F}'.is_default_ignorable()); // HANGUL CHOSEONG FILLER
assert!('\u{200B}'.is_default_ignorable()); // ZERO WIDTH SPACE
assert!('\u{E0041}'.is_default_ignorable()); // TAG LATIN CAPITAL LETTER A
assert!(!'۝'.is_default_ignorable()); // ARABIC END OF AYAH
assert!(!'𓐲'.is_default_ignorable()); // EGYPTIAN HIEROGLYPH INSERT AT TOP START
assert!(!' '.is_default_ignorable());
assert!(!'\n'.is_default_ignorable());
assert!(!'\0'.is_default_ignorable());
assert!(!'q'.is_default_ignorable());
```

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1267).
