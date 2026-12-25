# `PoisonError`: `into_inner`, `get_ref` and `get_mut`

## `into_inner`

```rust
pub fn into_inner(self) -> T
```

`impl<T> PoisonError<T>`. Stable since 1.2.0.

Consumes this error indicating that a lock is poisoned, returning the
associated data.

### Examples

```rust
use std::collections::HashSet;
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(HashSet::new()));

// poison the mutex
let c_mutex = Arc::clone(&mutex);
let _ = thread::spawn(move || {
    let mut data = c_mutex.lock().unwrap();
    data.insert(10);
    panic!();
}).join();

let p_err = mutex.lock().unwrap_err();
let data = p_err.into_inner();
println!("recovered {} items", data.len());
```

## `get_ref`

```rust
pub fn get_ref(&self) -> &T
```

`impl<T> PoisonError<T>`. Stable since 1.2.0.

Reaches into this error indicating that a lock is poisoned, returning a
reference to the associated data.

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T> PoisonError<T>`. Stable since 1.2.0.

Reaches into this error indicating that a lock is poisoned, returning a
mutable reference to the associated data.

Source: [`poison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison.rs#L312).
