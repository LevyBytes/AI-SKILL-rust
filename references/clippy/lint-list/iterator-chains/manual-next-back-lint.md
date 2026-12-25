# `clippy::manual_next_back` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.71.0.

Message: manual reverse iteration of `DoubleEndedIterator`

## What it does

Checks for `.rev().next()` on a `DoubleEndedIterator`

## Why is this bad?

`.next_back()` is cleaner.

## Example

```rust,no_run
# let foo = [0; 10];
foo.iter().rev().next();
```

Use instead:

```rust,no_run
# let foo = [0; 10];
foo.iter().next_back();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1969).
