# `std::task::Context` struct and the `core::task` module

## `Context` struct

```rust
pub struct Context<'a> { /* private fields */ }
```

`std::task::Context`, also `core::task::Context`. Stable since 1.36.0.

The context of an asynchronous task.

Currently, `Context` only serves to provide access to a [`&Waker`](waker-struct/waker-struct.md)
which can be used to wake the current task.

### `from_waker`

```rust
#[must_use]
pub const fn from_waker(waker: &'a Waker) -> Self
```

`impl<'a> Context<'a>`. Stable since 1.36.0; const since 1.82.0.

Creates a new `Context` from a [`&Waker`](waker-struct/waker-struct.md).

### `waker`

```rust
#[must_use]
pub const fn waker(&self) -> &'a Waker
```

`impl<'a> Context<'a>`. Stable since 1.36.0; const since 1.82.0.

Returns a reference to the [`Waker`](waker-struct/waker-struct.md) for the current task.

### `local_waker`

```rust
pub const fn local_waker(&self) -> &'a LocalWaker
```

`impl<'a> Context<'a>`. Nightly-only: `local_waker`.

Returns a reference to the [`LocalWaker`](local-waker-struct/local-waker-struct.md) for the current task.

### `ext`

```rust
pub const fn ext(&mut self) -> &mut dyn Any
```

`impl<'a> Context<'a>`. Nightly-only: `context_ext`.

Returns a reference to the extension data for the current task.

### Trait implementations

```rust
impl Debug for Context<'_>
```

## `core::task` module

Module `core::task`. Stable since 1.36.0.

Types and Traits for working with asynchronous tasks.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L218), [`task`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/mod.rs).
