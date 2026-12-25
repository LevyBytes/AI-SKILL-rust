# `clippy::unnecessary_literal_bound` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.84.0.

Message: detects &str that could be &'static str in function return types

## What it does

Detects functions that are written to return `&str` that could return `&'static str` but instead return a `&'a str`.

## Why is this bad?

This leaves the caller unable to use the `&str` as `&'static str`, causing unnecessary allocations or confusion.
This is also most likely what you meant to write.

## Example

```rust,no_run
# struct MyType;
impl MyType {
    fn returns_literal(&self) -> &str {
        "Literal"
    }
}
```

Use instead:

```rust,no_run
# struct MyType;
impl MyType {
    fn returns_literal(&self) -> &'static str {
        "Literal"
    }
}
```

Or, in case you may return a non-literal `str` in future:

```rust,no_run
# struct MyType;
impl MyType {
    fn returns_literal<'a>(&'a self) -> &'a str {
        "Literal"
    }
}
```

Source: [`unnecessary_literal_bound.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_literal_bound.rs#L12).
