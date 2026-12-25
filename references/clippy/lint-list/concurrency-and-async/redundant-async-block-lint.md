# `clippy::redundant_async_block` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.70.0.

Message: `async { future.await }` can be replaced by `future`

## What it does

Checks for `async` block that only returns `await` on a future.

## Why is this bad?

It is simpler and more efficient to use the future directly.

## Example

```rust,no_run
let f = async {
    1 + 2
};
let fut = async {
    f.await
};
```

Use instead:

```rust,no_run
let f = async {
    1 + 2
};
let fut = f;
```

Source: [`redundant_async_block.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_async_block.rs#L10).
