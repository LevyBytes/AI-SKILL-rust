# `clippy::needless_raw_string_hashes` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.72.0.

Message: suggests reducing the number of hashes around a raw string literal

## What it does

Checks for raw string literals with an unnecessary amount of hashes around them.

## Why is this bad?

It's just unnecessary, and makes it look like there's more escaping needed than is actually
necessary.

## Example

```rust,no_run
let r = r###"Hello, "world"!"###;
```

Use instead:

```rust,no_run
let r = r#"Hello, "world"!"#;
```

## Configuration

- [`allow-one-hash-in-raw-strings`](../../configuration/lint-configuration/code-style/format-raw-string-and-macro-brace-options.md#allow-one-hash-in-raw-strings): Whether to allow `r#""#` when `r""` can be used (default: `false`)

Source: [`raw_strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/raw_strings.rs#L12).
