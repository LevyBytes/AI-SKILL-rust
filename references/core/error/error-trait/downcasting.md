# `Error`: downcasting `dyn Error` with `is`, `downcast_ref` and `downcast_mut`

## `is`

```rust
pub fn is<T: Error + 'static>(&self) -> bool
```

`impl dyn Error + 'static`. Stable since 1.3.0.

Returns `true` if the inner type is the same as `T`.

## `downcast_ref`

```rust
pub fn downcast_ref<T: Error + 'static>(&self) -> Option<&T>
```

`impl dyn Error + 'static`. Stable since 1.3.0.

Returns some reference to the inner value if it is of type `T`, or
`None` if it isn't.

## `downcast_mut`

```rust
pub fn downcast_mut<T: Error + 'static>(&mut self) -> Option<&mut T>
```

`impl dyn Error + 'static`. Stable since 1.3.0.

Returns some mutable reference to the inner value if it is of type `T`, or
`None` if it isn't.

## `is` for `dyn Error + Send + 'static`

```rust
pub fn is<T: Error + 'static>(&self) -> bool
```

`impl dyn Error + Send + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

## `downcast_ref` for `dyn Error + Send + 'static`

```rust
pub fn downcast_ref<T: Error + 'static>(&self) -> Option<&T>
```

`impl dyn Error + Send + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

## `downcast_mut` for `dyn Error + Send + 'static`

```rust
pub fn downcast_mut<T: Error + 'static>(&mut self) -> Option<&mut T>
```

`impl dyn Error + Send + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

## `is` for `dyn Error + Send + Sync + 'static`

```rust
pub fn is<T: Error + 'static>(&self) -> bool
```

`impl dyn Error + Send + Sync + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

## `downcast_ref` for `dyn Error + Send + Sync + 'static`

```rust
pub fn downcast_ref<T: Error + 'static>(&self) -> Option<&T>
```

`impl dyn Error + Send + Sync + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

## `downcast_mut` for `dyn Error + Send + Sync + 'static`

```rust
pub fn downcast_mut<T: Error + 'static>(&mut self) -> Option<&mut T>
```

`impl dyn Error + Send + Sync + 'static`. Stable since 1.3.0.

Forwards to the method defined on the type `dyn Error`.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L279).
