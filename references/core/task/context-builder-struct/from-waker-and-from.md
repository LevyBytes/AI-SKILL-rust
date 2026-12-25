# `ContextBuilder`: `from_waker` and `from`

## `from_waker`

```rust
pub const fn from_waker(waker: &'a Waker) -> Self
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `local_waker`.

Creates a ContextBuilder from a Waker.

## `from`

```rust
pub const fn from(cx: &'a mut Context<'_>) -> Self
```

`impl<'a> ContextBuilder<'a>`. Nightly-only: `context_ext`.

Creates a ContextBuilder from an existing Context.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L319).
