# `clippy::double_parens` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: Warn on unnecessary double parentheses

## What it does

Checks for unnecessary double parentheses.

## Why is this bad?

This makes code harder to read and might indicate a
mistake.

## Example

```rust,no_run
fn simple_double_parens() -> i32 {
    ((0))
}

# fn foo(bar: usize) {}
foo((0));
```

Use instead:

```rust,no_run
fn simple_no_parens() -> i32 {
    (0)
}

# fn foo(bar: usize) {}
foo(0);
```

Source: [`double_parens.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/double_parens.rs#L7).
