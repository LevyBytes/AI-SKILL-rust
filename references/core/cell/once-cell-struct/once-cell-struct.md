# `std::cell::OnceCell` struct

`std::cell::OnceCell`, also `core::cell::OnceCell`.

```rust
pub struct OnceCell<T> { /* private fields */ }
```

Stable since 1.70.0.

A cell which can nominally be written to only once.

This allows obtaining a shared `&T` reference to its inner value without copying or replacing
it (unlike [`Cell`](../cell-struct/cell-struct.md)), and without runtime borrow checks (unlike [`RefCell`](../ref-cell-struct/ref-cell-struct.md)). However,
only immutable references can be obtained unless one has a mutable reference to the cell
itself. In the same vein, the cell can only be re-initialized with such a mutable reference.

A `OnceCell` can be thought of as a safe abstraction over uninitialized data that becomes
initialized once written.

For a thread-safe version of this struct, see [`std::sync::OnceLock`](../../../std/sync/once-lock-struct/once-lock-struct.md).

## Examples

```rust
use std::cell::OnceCell;

let cell = OnceCell::new();
assert!(cell.get().is_none());

let value: &String = cell.get_or_init(|| {
    "Hello, World!".to_string()
});
assert_eq!(value, "Hello, World!");
assert!(cell.get().is_some());
```

## Trait implementations

```rust
impl<T> Default for OnceCell<T>
impl<T: Debug> Debug for OnceCell<T>
impl<T: Clone> Clone for OnceCell<T>
impl<T: PartialEq> PartialEq for OnceCell<T>
impl<T: Eq> Eq for OnceCell<T>
impl<T> From<T> for OnceCell<T>
impl<T> !Sync for OnceCell<T>
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L35).
