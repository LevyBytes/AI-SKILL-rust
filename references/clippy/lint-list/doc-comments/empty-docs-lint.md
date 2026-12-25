# `clippy::empty_docs` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.78.0.

Message: docstrings exist but documentation is empty

## What it does

Detects documentation that is empty.

## Why is this bad?

Empty docs clutter code without adding value, reducing readability and maintainability.

## Example

```rust,no_run
///
fn returns_true() -> bool {
    true
}
```

Use instead:

```rust,no_run
fn returns_true() -> bool {
    true
}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L399).
