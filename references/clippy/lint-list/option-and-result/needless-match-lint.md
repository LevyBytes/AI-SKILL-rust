# `clippy::needless_match` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.61.0.

Message: `match` or match-like `if let` that are unnecessary

## What it does

Checks for unnecessary `match` or match-like `if let` returns for `Option` and `Result`
when function signatures are the same.

## Why is this bad?

This `match` block does nothing and might not be what the coder intended.

## Example

```rust,ignore
fn foo() -> Result<(), i32> {
    match result {
        Ok(val) => Ok(val),
        Err(err) => Err(err),
    }
}

fn bar() -> Option<i32> {
    if let Some(val) = option {
        Some(val)
    } else {
        None
    }
}
```

Could be replaced as

```rust,ignore
fn foo() -> Result<(), i32> {
    result
}

fn bar() -> Option<i32> {
    option
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L591).
