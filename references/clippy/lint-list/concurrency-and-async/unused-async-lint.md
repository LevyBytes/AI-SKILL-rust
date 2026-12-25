# `clippy::unused_async` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.54.0.

Message: finds async functions with no await statements

## What it does

Checks for functions that are declared `async` but have no `.await`s inside of them.

## Why is this bad?

Async functions with no async code create overhead, both mentally and computationally.
Callers of async methods either need to be calling from an async function themselves or run it on an executor, both of which
causes runtime overhead and hassle for the caller.

## Example

```rust,no_run
async fn get_random_number() -> i64 {
    4 // Chosen by fair dice roll. Guaranteed to be random.
}
let number_future = get_random_number();
```

Use instead:

```rust,no_run
fn get_random_number_improved() -> i64 {
    4 // Chosen by fair dice roll. Guaranteed to be random.
}
let number_future = async { get_random_number_improved() };
```

Source: [`unused_async.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_async.rs#L17).
