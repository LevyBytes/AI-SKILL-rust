# `clippy::doc_link_with_quotes` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.63.0.

Message: possible typo for an intra-doc link

## What it does

Detects the syntax `['foo']` in documentation comments (notice quotes instead of backticks)
outside of code blocks

## Why is this bad?

It is likely a typo when defining an intra-doc link

## Example

```rust,no_run
/// See also: ['foo']
fn bar() {}
```

Use instead:

```rust,no_run
/// See also: [`foo`]
fn bar() {}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L209).
