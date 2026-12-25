# `clippy::await_holding_lock` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.45.0.

Message: inside an async function, holding a `MutexGuard` while calling `await`

## What it does

Checks for calls to `await` while holding a non-async-aware
`MutexGuard`.

## Why is this bad?

The Mutex types found in [`std::sync`](../../../std/sync/the-need-for-synchronization.md) and
[`parking_lot`](https://docs.rs/parking_lot/latest/parking_lot/) are
not designed to operate in an async context across await points.

There are two potential solutions. One is to use an async-aware `Mutex`
type. Many asynchronous foundation crates provide such a `Mutex` type.
The other solution is to ensure the mutex is unlocked before calling
`await`, either by introducing a scope or an explicit call to
[`Drop::drop`](../../../core/ops/drop-trait/drop-trait.md).

## Known problems

Will report false positive for explicitly dropped guards
([#6446](https://github.com/rust-lang/rust-clippy/issues/6446)). A
workaround for this is to wrap the `.lock()` call in a block instead of
explicitly dropping the guard.

## Example

```rust,no_run
# use std::sync::Mutex;
# async fn baz() {}
async fn foo(x: &Mutex<u32>) {
  let mut guard = x.lock().unwrap();
  *guard += 1;
  baz().await;
}

async fn bar(x: &Mutex<u32>) {
  let mut guard = x.lock().unwrap();
  *guard += 1;
  drop(guard); // explicit drop
  baz().await;
}
```

Use instead:

```rust,no_run
# use std::sync::Mutex;
# async fn baz() {}
async fn foo(x: &Mutex<u32>) {
  {
    let mut guard = x.lock().unwrap();
    *guard += 1;
  }
  baz().await;
}

async fn bar(x: &Mutex<u32>) {
  {
    let mut guard = x.lock().unwrap();
    *guard += 1;
  } // guard dropped here at end of scope
  baz().await;
}
```

Source: [`await_holding_invalid.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/await_holding_invalid.rs#L50).
