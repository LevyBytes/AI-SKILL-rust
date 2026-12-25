# `AtomicBool`: flipping the flag with `fetch_not`

```rust
pub fn fetch_not(&self, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.81.0; const is nightly-only: `const_atomic`.

Logical "not" with a boolean value.

Performs a logical "not" operation on the current value, and sets
the new value to the result.

Returns the previous value.

`fetch_not` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. All ordering modes are possible. Note that using
[`Acquire`](../../ordering-enum.md) makes the store part of this operation [`Relaxed`](../../ordering-enum.md), and
using [`Release`](../../ordering-enum.md) makes the load part [`Relaxed`](../../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

## Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_not(Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), false);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_not(Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), true);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1381).
