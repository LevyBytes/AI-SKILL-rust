# `clippy::return_and_then` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.86.0.

Message: using `Option::and_then` or `Result::and_then` to chain a computation that returns an `Option` or a `Result`

## What it does

Detect functions that end with `Option::and_then` or `Result::and_then`, and suggest using
the `?` operator instead.

## Why is this bad?

The `and_then` method is used to chain a computation that returns an `Option` or a `Result`.
This can be replaced with the `?` operator, which is more concise and idiomatic.

## Example

```rust,no_run
fn test(opt: Option<i32>) -> Option<i32> {
    opt.and_then(|n| {
        if n > 1 {
            Some(n + 1)
        } else {
            None
       }
    })
}
```

Use instead:

```rust,no_run
fn test(opt: Option<i32>) -> Option<i32> {
    let n = opt?;
    if n > 1 {
        Some(n + 1)
    } else {
        None
    }
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3440).
