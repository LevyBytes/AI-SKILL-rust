# `AtomicBool`: deprecated `compare_and_swap` and its replacement

```rust
pub fn compare_and_swap(&self, current: bool, new: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`. Deprecated since 1.50.0: Use `compare_exchange` or `compare_exchange_weak` instead.

Stores a value into the [`bool`](../../../../primitive-types/bool-type/bool-type.md) if the current value is the same as the `current` value.

The return value is always the previous value. If it is equal to `current`, then the value
was updated.

[The `Ordering` argument of `compare_and_swap`](../compare-and-swap.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

## Migrating to `compare_exchange` and `compare_exchange_weak`

`compare_and_swap` is equivalent to `compare_exchange` with the following mapping for
memory orderings:

Original | Success | Failure
-------- | ------- | -------
Relaxed  | Relaxed | Relaxed
Acquire  | Acquire | Acquire
Release  | Release | Relaxed
AcqRel   | AcqRel  | Acquire
SeqCst   | SeqCst  | SeqCst

[Return types of `compare_and_swap` and `compare_exchange`](../compare-and-swap.md#migrating-to-compare_exchange-and-compare_exchange_weak).

[When to migrate to `compare_exchange_weak`](../compare-and-swap.md#migrating-to-compare_exchange-and-compare_exchange_weak).

## Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let some_bool = AtomicBool::new(true);

assert_eq!(some_bool.compare_and_swap(true, false, Ordering::Relaxed), true);
assert_eq!(some_bool.load(Ordering::Relaxed), false);

assert_eq!(some_bool.compare_and_swap(true, true, Ordering::Relaxed), false);
assert_eq!(some_bool.load(Ordering::Relaxed), false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L971).
