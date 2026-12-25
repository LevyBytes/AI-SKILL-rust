# `clippy::manual_main_separator_str` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.70.0.

Message: `&std::path::MAIN_SEPARATOR.to_string()` can be replaced by `std::path::MAIN_SEPARATOR_STR`

## What it does

Checks for references on `std::path::MAIN_SEPARATOR.to_string()` used
to build a `&str`.

## Why is this bad?

There exists a `std::path::MAIN_SEPARATOR_STR` which does not require
an extra memory allocation.

## Example

```rust,no_run
let s: &str = &std::path::MAIN_SEPARATOR.to_string();
```

Use instead:

```rust,no_run
let s: &str = std::path::MAIN_SEPARATOR_STR;
```

Source: [`manual_main_separator_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_main_separator_str.rs#L12).
