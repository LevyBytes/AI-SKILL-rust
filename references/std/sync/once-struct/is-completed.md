# `Once`: `is_completed`

```rust
pub fn is_completed(&self) -> bool
```

`impl Once`. Stable since 1.43.0.

Returns `true` if some [`call_once()`](call-once.md) call has completed
successfully. Specifically, `is_completed` will return false in
the following situations:

  * [`call_once()`](call-once.md) was not called at all,
  * [`call_once()`](call-once.md) was called, but has not yet completed,
  * the [`Once`](once-struct.md) instance is poisoned

This function returning `false` does not mean that [`Once`](once-struct.md) has not been
executed. For example, it may have been executed in the time between
when `is_completed` starts executing and when it returns, in which case
the `false` return value would be stale (but still permissible).

## Examples

```rust
use std::sync::Once;

static INIT: Once = Once::new();

assert_eq!(INIT.is_completed(), false);
INIT.call_once(|| {
    assert_eq!(INIT.is_completed(), false);
});
assert_eq!(INIT.is_completed(), true);
```

```rust
use std::sync::Once;
use std::thread;

static INIT: Once = Once::new();

assert_eq!(INIT.is_completed(), false);
let handle = thread::spawn(|| {
    INIT.call_once(|| panic!());
});
assert!(handle.join().is_err());
assert_eq!(INIT.is_completed(), false);
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L273).
