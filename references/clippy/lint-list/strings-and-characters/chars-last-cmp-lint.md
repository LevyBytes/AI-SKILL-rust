# `clippy::chars_last_cmp` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `.chars().last()` or `.chars().next_back()` to check if a string ends with a char

## What it does

Checks for usage of `_.chars().last()` or
`_.chars().next_back()` on a `str` to check if it ends with a given char.

## Why is this bad?

Readability, this can be written more concisely as
`_.ends_with(_)`.

## Example

```rust,no_run
# let name = "_";
name.chars().last() == Some('_') || name.chars().next_back() == Some('-');
```

Use instead:

```rust,no_run
# let name = "_";
name.ends_with('_') || name.ends_with('-');
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L319).
