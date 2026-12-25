# `clippy::large_futures` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.70.0.

Message: large future may lead to unexpected stack overflows

## What it does

It checks for the size of a `Future` created by `async fn` or `async {}`.

## Why is this bad?

Due to the current [unideal implementation](https://github.com/rust-lang/rust/issues/69826) of `Coroutine`,
large size of a `Future` may cause stack overflows.

## Example

```rust,no_run
async fn large_future(_x: [u8; 16 * 1024]) {}

pub async fn trigger() {
    large_future([0u8; 16 * 1024]).await;
}
```

`Box::pin` the big future instead.

```rust,no_run
async fn large_future(_x: [u8; 16 * 1024]) {}

pub async fn trigger() {
    Box::pin(large_future([0u8; 16 * 1024])).await;
}
```

## Configuration

- [`future-size-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#future-size-threshold): The maximum byte size a `Future` can have, before it triggers the `clippy::large_futures` lint (default: `16384`)

Source: [`large_futures.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/large_futures.rs#L12).
