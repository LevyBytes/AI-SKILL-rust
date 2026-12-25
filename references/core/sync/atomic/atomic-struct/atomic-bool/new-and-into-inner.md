# `AtomicBool`: creating and unwrapping with `new` and `into_inner`

## `new`

```rust
#[must_use]
pub const fn new(v: bool) -> AtomicBool
```

`impl Atomic<bool>`. Stable since 1.0.0; const since 1.24.0.

Creates a new `AtomicBool`.

### Examples

```rust
use std::sync::atomic::AtomicBool;

let atomic_true = AtomicBool::new(true);
let atomic_false = AtomicBool::new(false);
```

## `into_inner`

```rust
pub const fn into_inner(self) -> bool
```

`impl Atomic<bool>`. Stable since 1.15.0; const since 1.79.0.

Consumes the atomic and returns the contained value.

This is safe because passing `self` by value guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust
use std::sync::atomic::AtomicBool;

let some_bool = AtomicBool::new(true);
assert_eq!(some_bool.into_inner(), true);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L555).
