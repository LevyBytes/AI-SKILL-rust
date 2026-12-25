# `std::cell::RefCell` struct

`std::cell::RefCell`, also `core::cell::RefCell`.

```rust
pub struct RefCell<T: ?Sized> { /* private fields */ }
```

Stable since 1.0.0.

A mutable memory location with dynamically checked borrow rules

See the [module-level documentation](../cell-module.md) for more.

## Trait implementations

```rust
impl<T> Send for RefCell<T> where T: Send + ?Sized
impl<T: ?Sized> !Sync for RefCell<T>
impl<T: Clone> Clone for RefCell<T>
impl<T: Default> Default for RefCell<T>
impl<T: ?Sized + PartialEq> PartialEq for RefCell<T>
impl<T: ?Sized + Eq> Eq for RefCell<T>
impl<T: ?Sized + PartialOrd> PartialOrd for RefCell<T>
impl<T: ?Sized + Ord> Ord for RefCell<T>
impl<T> From<T> for RefCell<T>
impl<T: CoerceUnsized<U>, U> CoerceUnsized<RefCell<U>> for RefCell<T>
impl<T: ?Sized + Debug> Debug for RefCell<T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L852).
