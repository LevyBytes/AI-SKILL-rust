# `clippy::let_underscore_future` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.67.0.

Message: non-binding `let` on a future

## What it does

Checks for `let _ = <expr>` where the resulting type of expr implements `Future`

## Why is this bad?

Futures must be polled for work to be done. The original intention was most likely to await the future
and ignore the resulting value.

## Example

```rust,no_run
async fn foo() -> Result<(), ()> {
    Ok(())
}
let _ = foo();
```

Use instead:

```rust,no_run
# async fn context() {
async fn foo() -> Result<(), ()> {
    Ok(())
}
let _ = foo().await;
# }
```

Source: [`let_underscore.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_underscore.rs#L9).
