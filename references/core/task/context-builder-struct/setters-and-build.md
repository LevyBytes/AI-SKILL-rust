# `ContextBuilder`: `waker`, `local_waker`, `ext` and `build`

## `waker`

```rust
pub const fn waker(self, waker: &'a Waker) -> Self
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `context_ext`.

Sets the value for the waker on `Context`.

## `local_waker`

```rust
pub const fn local_waker(self, local_waker: &'a LocalWaker) -> Self
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `local_waker`.

Sets the value for the local waker on `Context`.

## `ext`

```rust
pub const fn ext(self, data: &'a mut dyn Any) -> Self
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `context_ext`.

Sets the value for the extension data on `Context`.

## `build`

```rust
pub const fn build(self) -> Context<'a>
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `local_waker`.

Builds the `Context`.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L351).
