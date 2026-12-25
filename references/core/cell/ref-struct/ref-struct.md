# `std::cell::Ref` struct

`std::cell::Ref`, also `core::cell::Ref`.

```rust
pub struct Ref<'b, T: ?Sized + 'b> { /* private fields */ }
```

Stable since 1.0.0.

Wraps a borrowed reference to a value in a `RefCell` box.
A wrapper type for an immutably borrowed value from a `RefCell<T>`.

See the [module-level documentation](../cell-module.md) for more.

## Trait implementations

```rust
impl<T: ?Sized> Deref for Ref<'_, T>
impl<T: ?Sized> DerefPure for Ref<'_, T>
impl<'b, T: ?Sized + Unsize<U>, U: ?Sized> CoerceUnsized<Ref<'b, U>> for Ref<'b, T>
impl<T: ?Sized + Display> Display for Ref<'_, T>
impl<'b, T: ?Sized> PinSafePointer for Ref<'b, T>
impl<T: ?Sized + Debug> Debug for Ref<'_, T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1617).
