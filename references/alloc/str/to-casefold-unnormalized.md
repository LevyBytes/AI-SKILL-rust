# `str`: `to_casefold_unnormalized`

```rust
pub fn to_casefold_unnormalized(&self) -> String
```

`impl str`. Nightly-only: `casefold`.

Returns the case-folded equivalent of this string slice, as a new [`String`](../string/string-struct/string-struct.md).

Case folding is a transformation, mostly matching lowercase, that is meant to be used
for case-insensitive string comparisons. Case-folded strings should not usually
be exposed directly to users.

For the precise specification of case folding, see
[Chapter 3 (Conformance)](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G63737)
of the Unicode standard.

Since some characters can expand into multiple characters when case folding,
this function returns a [`String`](../string/string-struct/string-struct.md) instead of modifying the parameter in-place.

No [normalization](https://www.unicode.org/faq/normalization.html) (e.g. NFC) is performed, so visually and semantically identical strings
might still casefold differently. For example, `"Å"` (U+00C5 LATIN CAPITAL LETTER A WITH RING ABOVE)
is considered distinct from `"Å"` (A followed by U+030A COMBINING RING ABOVE),
even though Unicode considers them canonically equivalent.

Like [`char::to_casefold_unnormalized()`](../../core/primitive-types/char-type/letter-case/to-casefold-unnormalized.md) this method does not handle language-specific
casing, like Turkish and Azeri I/ı/İ/i. See that method's documentation
for more information.

## Examples

Basic usage:

```rust
#![feature(casefold)]
let s0 = "HELLO";
let s1 = "Hello";

assert_eq!(s0.to_casefold_unnormalized(), s1.to_casefold_unnormalized());
assert_eq!(s0.to_casefold_unnormalized(), "hello")
```

Scripts without case are not changed:

```rust
#![feature(casefold)]
let new_year = "农历新年";

assert_eq!(new_year, new_year.to_casefold_unnormalized());
```

One character can become multiple:

```rust
#![feature(casefold)]
let s0 = "TSCHÜẞ";
let s1 = "TSCHÜSS";
let s2 = "tschüß";

assert_eq!(s0.to_casefold_unnormalized(), s1.to_casefold_unnormalized());
assert_eq!(s0.to_casefold_unnormalized(), s2.to_casefold_unnormalized());
assert_eq!(s0.to_casefold_unnormalized(), "tschüss");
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
assert_eq!(comp.to_casefold_unnormalized(), "\u{E5}");
assert_eq!(decomp.to_casefold_unnormalized(), "a\u{030A}");
```

Source: [`str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/str.rs#L758).
