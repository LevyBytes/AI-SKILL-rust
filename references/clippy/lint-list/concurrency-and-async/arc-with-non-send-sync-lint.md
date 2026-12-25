# `clippy::arc_with_non_send_sync` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.72.0.

Message: using `Arc` with a type that does not implement `Send` and `Sync`

## What it does.

This lint warns when you use `Arc` with a type that does not implement `Send` or `Sync`.

## Why is this bad?

`Arc<T>` is a thread-safe `Rc<T>` and guarantees that updates to the reference counter
use atomic operations. To send an `Arc<T>` across thread boundaries and
share ownership between multiple threads, `T` must be [both `Send` and `Sync`](../../../alloc/sync/arc-struct/thread-safety.md#thread-safety),
so either `T` should be made `Send + Sync` or an `Rc` should be used instead of an `Arc`.

## Example

```rust,no_run
# use std::cell::RefCell;
# use std::sync::Arc;

fn main() {
    // This is fine, as `i32` implements `Send` and `Sync`.
    let a = Arc::new(42);

    // `RefCell` is `!Sync`, so either the `Arc` should be replaced with an `Rc`
    // or the `RefCell` replaced with something like a `RwLock`
    let b = Arc::new(RefCell::new(42));
}
```

Source: [`arc_with_non_send_sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/arc_with_non_send_sync.rs#L12).
