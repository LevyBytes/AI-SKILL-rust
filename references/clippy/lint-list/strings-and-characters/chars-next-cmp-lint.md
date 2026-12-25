# `clippy::chars_next_cmp` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `.chars().next()` to check if a string starts with a char

## What it does

Checks for usage of `.chars().next()` on a `str` to check
if it starts with a given char.

## Why is this bad?

Readability, this can be written more concisely as
`_.starts_with(_)`.

## Example

```rust,no_run
let name = "foo";
if name.chars().next() == Some('_') {};
```

Use instead:

```rust,no_run
let name = "foo";
if name.starts_with('_') {};
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L345).
