# `AtomicBool`: replacing the `bool` with `swap`

```rust
pub fn swap(&self, val: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Stores a value into the bool, returning the previous value.

[The `Ordering` argument of `swap`](../swap.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

## Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let some_bool = AtomicBool::new(true);

assert_eq!(some_bool.swap(false, Ordering::Relaxed), true);
assert_eq!(some_bool.load(Ordering::Relaxed), false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L902).
