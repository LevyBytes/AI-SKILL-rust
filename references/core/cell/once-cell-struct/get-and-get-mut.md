# `OnceCell`: `get` and `get_mut`

## `get`

```rust
pub fn get(&self) -> Option<&T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0.

Gets the reference to the underlying value.

Returns `None` if the cell is uninitialized.

## `get_mut`

```rust
pub fn get_mut(&mut self) -> Option<&mut T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0.

Gets the mutable reference to the underlying value.

Returns `None` if the cell is uninitialized.

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L80).
