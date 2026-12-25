# `OnceLock`: `get` and `get_mut`

## `get`

```rust
pub fn get(&self) -> Option<&T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Gets the reference to the underlying value.

Returns `None` if the cell is uninitialized, or being initialized.
This method never blocks.

## `get_mut`

```rust
pub fn get_mut(&mut self) -> Option<&mut T>
```

`impl<T> OnceLock<T>`. Stable since 1.70.0.

Gets the mutable reference to the underlying value.

Returns `None` if the cell is uninitialized.

This method never blocks. Since it borrows the `OnceLock` mutably,
it is statically guaranteed that no active borrows to the `OnceLock`
exist, including from other threads.

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L184).
