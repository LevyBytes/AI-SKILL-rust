# `Once`: `wait` and `wait_force`

## `wait`

```rust
pub fn wait(&self)
```

`impl Once`. Stable since 1.86.0.

Blocks the current thread until initialization has completed.

### Example

```rust
use std::sync::Once;
use std::thread;

static READY: Once = Once::new();

let thread = thread::spawn(|| {
    READY.wait();
    println!("everything is ready");
});

READY.call_once(|| println!("performing setup"));
```

### Panics

If this [`Once`](once-struct.md) has been poisoned because an initialization closure has
panicked, this method will also panic. Use [`wait_force`](#wait_force)
if this behavior is not desired.

## `wait_force`

```rust
pub fn wait_force(&self)
```

`impl Once`. Stable since 1.86.0.

Blocks the current thread until initialization has completed, ignoring
poisoning.

If this [`Once`](once-struct.md) has been poisoned, this function blocks until it
becomes completed, unlike [`Once::wait()`](#wait), which panics in this case.

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L303).
