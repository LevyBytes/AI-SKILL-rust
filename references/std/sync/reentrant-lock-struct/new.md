# `ReentrantLock`: `new`

```rust
pub const fn new(t: T) -> ReentrantLock<T>
```

`impl<T> ReentrantLock<T>`. Nightly-only: `reentrant_lock`.

Creates a new re-entrant lock in an unlocked state ready for use.

## Examples

```rust
#![feature(reentrant_lock)]
use std::sync::ReentrantLock;

let lock = ReentrantLock::new(0);
```

Source: [`reentrant_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/reentrant_lock.rs#L229).
