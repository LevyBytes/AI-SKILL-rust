# `AtomicBool`: setting and toggling a flag with `fetch_or` and `fetch_xor`

## `fetch_or`

```rust
pub fn fetch_or(&self, val: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Logical "or" with a boolean value.

Performs a logical "or" operation on the current value and the argument `val`, and sets the
new value to the result.

Returns the previous value.

[The `Ordering` argument of `fetch_or`](../fetch-or.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_or(false, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), true);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_or(true, Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), true);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_or(false, Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), false);
```

## `fetch_xor`

```rust
pub fn fetch_xor(&self, val: bool, order: Ordering) -> bool
```

`impl Atomic<bool>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Logical "xor" with a boolean value.

Performs a logical "xor" operation on the current value and the argument `val`, and sets
the new value to the result.

Returns the previous value.

[The `Ordering` argument of `fetch_xor`](../fetch-xor.md).

**Note:** This method is only available on platforms that support atomic
operations on `u8`.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_xor(false, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), true);

let foo = AtomicBool::new(true);
assert_eq!(foo.fetch_xor(true, Ordering::SeqCst), true);
assert_eq!(foo.load(Ordering::SeqCst), false);

let foo = AtomicBool::new(false);
assert_eq!(foo.fetch_xor(false, Ordering::SeqCst), false);
assert_eq!(foo.load(Ordering::SeqCst), false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1299).
