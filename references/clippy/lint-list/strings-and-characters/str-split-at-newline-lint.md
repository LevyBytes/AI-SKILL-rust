# `clippy::str_split_at_newline` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: splitting a trimmed string at hard-coded newlines

## What it does

Checks for usages of `str.trim().split("\n")` and `str.trim().split("\r\n")`.

## Why is this bad?

Hard-coding the line endings makes the code less compatible. `str.lines` should be used instead.

## Example

```rust,no_run
"some\ntext\nwith\nnewlines\n".trim().split('\n');
```

Use instead:

```rust,no_run
"some\ntext\nwith\nnewlines\n".lines();
```

## Known Problems

This lint cannot detect if the split is intentionally restricted to a single type of newline (`"\n"` or
`"\r\n"`), for example during the parsing of a specific file format in which precisely one newline type is
valid.

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3755).
