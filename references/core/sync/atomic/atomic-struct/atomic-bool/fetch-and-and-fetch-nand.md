# `AtomicBool`: logical "and" and "nand" with `fetch_and` and `fetch_nand`

## `fetch_and`

```rust
pub fn fetch_and(&self, val: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Logical "and" with a boolean value.

Performs a logical "and" operation on the current value and the argument `val`, and sets
the new value to the result.

Returns the previous value.

[The `Ordering` argument of `fetch_and`](../fetch-and.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_and(false, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), false);

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_and(true, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), true);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_and(false, Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), false);
```

## `fetch_nand`

```rust
pub fn fetch_nand(&self, val: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Logical "nand" with a boolean value.

Performs a logical "nand" operation on the current value and the argument `val`, and sets
the new value to the result.

Returns the previous value.

`fetch_nand` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. All ordering modes are possible. Note that using
[`Acquire`](../../ordering-enum.md) makes the store part of this operation [`Relaxed`](../../ordering-enum.md), and
using [`Release`](../../ordering-enum.md) makes the load part [`Relaxed`](../../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_nand(false, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), true);

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_nand(true, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst) as usize, 0);
assert_eq!(foo.load(Ordering::SeqCst), false);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_nand(false, Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), true);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1201).
