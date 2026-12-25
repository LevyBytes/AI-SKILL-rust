# `clippy::single_char_add_str` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: `push_str()` or `insert_str()` used with a single-character string literal as parameter

## What it does

Warns when using `push_str`/`insert_str` with a single-character string literal
where `push`/`insert` with a `char` would work fine.

## Why is this bad?

It's less clear that we are pushing a single character.

## Example

```rust,no_run
# let mut string = String::new();
string.insert_str(0, "R");
string.push_str("R");
```

Use instead:

```rust,no_run
# let mut string = String::new();
string.insert(0, 'R');
string.push('R');
```

## Past names

- `clippy::single_char_push_str`

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3614).
