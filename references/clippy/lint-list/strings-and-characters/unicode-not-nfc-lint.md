# `clippy::unicode_not_nfc` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: using a Unicode literal not in NFC normal form (see \[Unicode tr15\](http://www.unicode.org/reports/tr15/) for further information)

## What it does

Checks for string literals that contain Unicode in a form
that is not equal to its
[NFC-recomposition](http://www.unicode.org/reports/tr15/#Norm_Forms).

## Why is this bad?

If such a string is compared to another, the results
may be surprising.

## Example

You may not see it, but "à"" and "à"" aren't the same string. The
former when escaped is actually `"a\u{300}"` while the latter is `"\u{e0}"`.

Source: [`unicode.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unicode.rs#L55).
