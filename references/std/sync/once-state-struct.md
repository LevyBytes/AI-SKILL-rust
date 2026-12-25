# `std::sync::OnceState` struct

```rust
pub struct OnceState { /* private fields */ }
```

`std::sync::OnceState`. Stable since 1.51.0.

State yielded to [`Once::call_once_force()`](once-struct/call-once-force.md)’s closure parameter. The state
can be used to query the poison status of the [`Once`](once-struct/once-struct.md).

## `is_poisoned`

```rust
pub fn is_poisoned(&self) -> bool
```

`impl OnceState`. Stable since 1.51.0.

Returns `true` if the associated [`Once`](once-struct/once-struct.md) was poisoned prior to the
invocation of the closure passed to [`Once::call_once_force()`](once-struct/call-once-force.md).

### Examples

A poisoned [`Once`](once-struct/once-struct.md):

```rust
use std::sync::Once;
use std::thread;

static INIT: Once = Once::new();

// poison the once
let handle = thread::spawn(|| {
    INIT.call_once(|| panic!());
});
assert!(handle.join().is_err());

INIT.call_once_force(|state| {
    assert!(state.is_poisoned());
});
```

An unpoisoned [`Once`](once-struct/once-struct.md):

```rust
use std::sync::Once;

static INIT: Once = Once::new();

INIT.call_once_force(|state| {
    assert!(!state.is_poisoned());
});
```

## Trait implementations

```rust
impl Debug for OnceState
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L48).
