# `AtomicBool`: switching between atomic and plain access with `get_mut` and `from_mut`

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut bool
```

`impl Atomic<bool>`. Stable since 1.15.0; const is nightly-only: `const_atomic`.

Returns a mutable reference to the underlying [`bool`](../../../../primitive-types/bool-type/bool-type.md).

This is safe because the mutable reference guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let mut some_bool = AtomicBool::new(true);
assert_eq!(*some_bool.get_mut(), true);
*some_bool.get_mut() = false;
assert_eq!(some_bool.load(Ordering::SeqCst), false);
```

## `from_mut`

```rust
pub fn from_mut(v: &mut bool) -> &mut Self
```

`impl Atomic<bool>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets atomic access to a `&mut bool`.

### Examples

```rust
use std::sync::atomic::{AtomicBool, Ordering};

let mut some_bool = true;
let a = AtomicBool::from_mut(&mut some_bool);
a.store(false, Ordering::Relaxed);
assert_eq!(some_bool, false);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L636).
