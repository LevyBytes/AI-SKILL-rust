# `OnceLock`: `into_inner` and `take`

## `into_inner`

```rust
pub fn into_inner(self) -> Option<T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Consumes the `OnceLock`, returning the wrapped value. Returns
`None` if the cell was uninitialized.

### Examples

```rust
use std::sync::OnceLock;

let cell: OnceLock<String> = OnceLock::new();
assert_eq!(cell.into_inner(), None);

let cell = OnceLock::new();
cell.set("hello".to_string()).unwrap();
assert_eq!(cell.into_inner(), Some("hello".to_string()));
```

## `take`

```rust
pub fn take(&mut self) -> Option<T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Takes the value out of this `OnceLock`, moving it back to an uninitialized state.

Has no effect and returns `None` if the `OnceLock` was uninitialized.

Since this method borrows the `OnceLock` mutably, it is statically guaranteed that
no active borrows to the `OnceLock` exist, including from other threads.

### Examples

```rust
use std::sync::OnceLock;

let mut cell: OnceLock<String> = OnceLock::new();
assert_eq!(cell.take(), None);

let mut cell = OnceLock::new();
cell.set("hello".to_string()).unwrap();
assert_eq!(cell.take(), Some("hello".to_string()));
assert_eq!(cell.get(), None);
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L507).
