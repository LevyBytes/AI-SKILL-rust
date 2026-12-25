# `clippy::non_ascii_literal` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using any literal non-ASCII chars in a string literal instead of using the `\u` escape

## What it does

Checks for non-ASCII characters in string and char literals.

## Why restrict this?

Yeah, we know, the 90's called and wanted their charset
back. Even so, there still are editors and other programs out there that
don't work well with Unicode. So if the code is meant to be used
internationally, on multiple operating systems, or has other portability
requirements, activating this lint could be useful.

## Example

```rust,no_run
let x = String::from("€");
```

Use instead:

```rust,no_run
let x = String::from("\u{20ac}");
```

Source: [`unicode.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unicode.rs#L29).
