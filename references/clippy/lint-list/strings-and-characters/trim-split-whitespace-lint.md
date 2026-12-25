# `clippy::trim_split_whitespace` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.62.0.

Message: using `str::trim()` or alike before `str::split_whitespace`

## What it does

Warns about calling `str::trim` (or variants) before `str::split_whitespace`.

## Why is this bad?

`split_whitespace` already ignores leading and trailing whitespace.

## Example

```rust,no_run
" A B C ".trim().split_whitespace();
```

Use instead:

```rust,no_run
" A B C ".split_whitespace();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4074).
