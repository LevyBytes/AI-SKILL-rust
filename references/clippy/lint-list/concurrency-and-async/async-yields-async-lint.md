# `clippy::async_yields_async` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.48.0.

Message: async blocks that return a type that can be awaited

## What it does

Checks for async blocks that yield values of types
that can themselves be awaited.

## Why is this bad?

An await is likely missing.

## Example

```rust,no_run
async fn foo() {}

fn bar() {
  let x = async {
    foo()
  };
}
```

Use instead:

```rust,no_run
async fn foo() {}

fn bar() {
  let x = async {
    foo().await
  };
}
```

Source: [`async_yields_async.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/async_yields_async.rs#L12).
