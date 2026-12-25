# `clippy::manual_async_fn` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.45.0.

Message: manual implementations of `async` functions can be simplified using the dedicated syntax

## What it does

It checks for manual implementations of `async` functions.

## Why is this bad?

It's more idiomatic to use the dedicated syntax.

## Example

```rust,no_run
use std::future::Future;

fn foo() -> impl Future<Output = i32> { async { 42 } }
```

Use instead:

```rust,no_run
async fn foo() -> i32 { 42 }
```

Source: [`manual_async_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_async_fn.rs#L15).
