# `std::cell::RefMut` struct

`std::cell::RefMut`, also `core::cell::RefMut`.

```rust
pub struct RefMut<'b, T: ?Sized + 'b> { /* private fields */ }
```

Stable since 1.0.0.

A wrapper type for a mutably borrowed value from a `RefCell<T>`.

See the [module-level documentation](../cell-module.md) for more.

## Trait implementations

```rust
impl<T: ?Sized> Deref for RefMut<'_, T>
impl<T: ?Sized> DerefMut for RefMut<'_, T>
impl<T: ?Sized> DerefPure for RefMut<'_, T>
impl<'b, T: ?Sized + Unsize<U>, U: ?Sized> CoerceUnsized<RefMut<'b, U>> for RefMut<'b, T>
impl<T: ?Sized + Display> Display for RefMut<'_, T>
impl<'b, T: ?Sized> PinSafePointer for RefMut<'b, T>
impl<T: ?Sized + Debug> Debug for RefMut<'_, T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2100).
