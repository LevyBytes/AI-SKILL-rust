# `str`: `eq_ignore_case_unnormalized`

```rust
#[must_use]
pub fn eq_ignore_case_unnormalized(&self, other: &str) -> bool
```

`impl str`. Nightly-only: `casefold`.

Checks that two strings are a caseless match, according to
[Definition 144](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G53513) in Chapter 3 of the Unicode Standard.

Same as `a.to_casefold_unnormalized() == b.to_casefold_unnormalized()`,
but without allocating. See that method's documentation,
as well as [`char::to_casefold_unnormalized()`](../../char-type/letter-case/to-casefold-unnormalized.md),
for more information about case folding.

No [normalization](https://www.unicode.org/faq/normalization.html) (e.g. NFC) is performed, so visually and semantically identical strings
might still compare unequal. For example, `"Å"` (U+00C5 LATIN CAPITAL LETTER A WITH RING ABOVE)
is considered distinct from `"Å"` (A followed by U+030A COMBINING RING ABOVE),
even though Unicode considers them canonically equivalent.

In addition, this method is independent of language/locale,
so the special behavior of I/ı/İ/i in Turkish and Azeri is not handled.

## Examples

```rust
#![feature(casefold)]
assert!("Ferris".eq_ignore_case_unnormalized("FERRIS"));
assert!("Ferrös".eq_ignore_case_unnormalized("FERRÖS"));
assert!("ẞ".eq_ignore_case_unnormalized("ss"));
```

No NFC [normalization](https://www.unicode.org/faq/normalization.html) is performed:

```rust
#![feature(casefold)]
// These two strings are visually and semantically identical...
let comp = "Å";
let decomp = "Å";

// ... but not codepoint-for-codepoint equal.
assert_eq!(comp, "\u{C5}");
assert_eq!(decomp, "A\u{030A}");

// Their case-foldings are likewise unequal:
assert!(!comp.eq_ignore_case_unnormalized(decomp));
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2905).
