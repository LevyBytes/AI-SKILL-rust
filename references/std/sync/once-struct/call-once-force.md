# `Once`: `call_once_force`

```rust
pub fn call_once_force<F>(&self, f: F)
where
    F: FnOnce(&OnceState),
```

`impl Once`. Stable since 1.51.0.

Performs the same function as [`call_once()`](call-once.md) except ignores poisoning.

Unlike [`call_once()`](call-once.md), if this [`Once`](once-struct.md) has been poisoned (i.e., a previous
call to [`call_once()`](call-once.md) or `call_once_force()` caused a panic), calling
`call_once_force()` will still invoke the closure `f` and will _not_
result in an immediate panic. If `f` panics, the [`Once`](once-struct.md) will remain
in a poison state. If `f` does _not_ panic, the [`Once`](once-struct.md) will no
longer be in a poison state and all future calls to [`call_once()`](call-once.md) or
`call_once_force()` will be no-ops.

The closure `f` is yielded a [`OnceState`](../once-state-struct.md) structure which can be used
to query the poison status of the [`Once`](once-struct.md).

## Examples

```rust
use std::sync::Once;
use std::thread;

static INIT: Once = Once::new();

// poison the once
let handle = thread::spawn(|| {
    INIT.call_once(|| panic!());
});
assert!(handle.join().is_err());

// poisoning propagates
let handle = thread::spawn(|| {
    INIT.call_once(|| {});
});
assert!(handle.join().is_err());

// call_once_force will still run and reset the poisoned state
INIT.call_once_force(|state| {
    assert!(state.is_poisoned());
});

// once any success happens, we stop propagating the poison
INIT.call_once(|| {});
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L217).
