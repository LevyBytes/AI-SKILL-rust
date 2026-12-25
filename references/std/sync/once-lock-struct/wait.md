# `OnceLock`: `wait`

```rust
pub fn wait(&self) -> &T
```

`impl<T> OnceLock<T>`. Stable since 1.86.0.

Blocks the current thread until the cell is initialized.

## Example

Waiting for a computation on another thread to finish:

```rust
use std::thread;
use std::sync::OnceLock;

let value = OnceLock::new();

thread::scope(|s| {
    s.spawn(|| value.set(1 + 1));

    let result = value.wait();
    assert_eq!(result, &2);
})
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L232).
