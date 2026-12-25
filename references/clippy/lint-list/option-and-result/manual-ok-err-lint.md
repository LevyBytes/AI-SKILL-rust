# `clippy::manual_ok_err` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.86.0.

Message: find manual implementations of `.ok()` or `.err()` on `Result`

## What it does

Checks for manual implementation of `.ok()` or `.err()`
on `Result` values.

## Why is this bad?

Using `.ok()` or `.err()` rather than a `match` or
`if let` is less complex and more readable.

## Example

```rust,no_run
# fn func() -> Result<u32, &'static str> { Ok(0) }
let a = match func() {
    Ok(v) => Some(v),
    Err(_) => None,
};
let b = if let Err(v) = func() {
    Some(v)
} else {
    None
};
```

Use instead:

```rust,no_run
# fn func() -> Result<u32, &'static str> { Ok(0) }
let a = func().ok();
let b = func().err();
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L164).
