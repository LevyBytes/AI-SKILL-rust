# `clippy::manual_noop_waker` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.96.0.

Message: manual implementations of noop wakers can be simplified using Waker::noop()

## What it does

Checks for manual implementations of `std::task::Wake` that are empty.

## Why is this bad?

`Waker::noop()` provides a more performant and cleaner way to create a
waker that does nothing, avoiding unnecessary `Arc` allocations and
reference count increments.

## Example

```rust
# use std::sync::Arc;
# use std::task::Wake;
struct MyWaker;
impl Wake for MyWaker {
    fn wake(self: Arc<Self>) {}
    fn wake_by_ref(self: &Arc<Self>) {}
}
```

Use instead:

```rust
use std::task::Waker;
let waker = Waker::noop();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_noop_waker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_noop_waker.rs#L8).
