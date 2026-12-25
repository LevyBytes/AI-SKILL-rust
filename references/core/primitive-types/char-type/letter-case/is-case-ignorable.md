# `char`: `is_case_ignorable`

```rust
#[must_use]
pub fn is_case_ignorable(self) -> bool
```

`impl char`. Nightly-only: `case_ignorable`.

Returns `true` if this `char` has the `Case_Ignorable` property. This narrow-use property
is used to implement context-dependent casing for the Greek letter sigma (uppercase 'Σ'),
which has two lowercase forms.

`Case_Ignorable` is [described](https://www.unicode.org/versions/latest/core-spec/chapter-3/#G63116) in Chapter 3 (Conformance) of the Unicode Core Specification,
and [specified](https://www.unicode.org/reports/tr44/#Case_Ignorable) in the Unicode Character Database [`DerivedCoreProperties.txt`](https://www.unicode.org/Public/UCD/latest/ucd/DerivedCoreProperties.txt).
See those resources, as well as [`to_lowercase()`](to-lowercase.md)'s documentation, for more information.

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L1300).
