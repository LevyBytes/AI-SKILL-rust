# `clippy::unused_async_trait_impl` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.98.0.

Message: finds async trait impl functions with no await statements

## What it does

Checks for trait method implementations that are declared `async` but have no `.await`s inside of them.

## Why is this bad?

Async functions with no async code create computational overhead.
Even though the trait requires the method to return a future,
returning a `core::future::ready` with the result is more efficient
as it reduces the number of states in the Future state machine by at least one.

Note that the behaviour is slightly different when using `core::future::ready`,
as the value is computed immediately and stored in a future for later retrieval at the first (and only valid) call to `poll`.
An `async` block generates code that completely defers the computation of this value until the Future is polled.

## Example

```rust,no_run
trait AsyncTrait {
    async fn get_random_number() -> i64;
}

impl AsyncTrait for () {
    async fn get_random_number() -> i64 {
        4 // Chosen by fair dice roll. Guaranteed to be random.
    }
}
```

Use instead:

```rust,no_run
trait AsyncTrait {
    async fn get_random_number() -> i64;
}

impl AsyncTrait for () {
    fn get_random_number() -> impl Future<Output = i64> {
        core::future::ready(4) // Chosen by fair dice roll. Guaranteed to be random.
    }
}
```

Source: [`unused_async.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_async.rs#L47).
