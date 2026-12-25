# `std::task::Poll` enum

`std::task::Poll`, also `core::task::Poll`.

```rust
#[must_use = "this `Poll` may be a `Pending` variant, which should be handled"]
pub enum Poll<T> {
    Ready(T),
    Pending,
}
```

Stable since 1.36.0.

Indicates whether a value is available or if the current task has been
scheduled to receive a wakeup instead.

This is returned by [`Future::poll`](../../future/future-poll.md).

## Variants

**`Ready`**: Represents that a value is immediately ready.

**`Pending`**: Represents that a value is not ready yet.

When a function returns `Pending`, the function *must* also
ensure that the current task is scheduled to be awoken when
progress can be made.

## Trait implementations

```rust
impl<T: Copy> Copy for Poll<T>
impl<T: Clone> Clone for Poll<T>
impl<T: Debug> Debug for Poll<T>
impl<T: Eq> Eq for Poll<T>
impl<T: PartialEq> StructuralPartialEq for Poll<T>
impl<T: PartialEq> PartialEq for Poll<T>
impl<T: Ord> Ord for Poll<T>
impl<T: PartialOrd> PartialOrd for Poll<T>
impl<T: Hash> Hash for Poll<T>
impl<T> From<T> for Poll<T>
impl<T, E> Try for Poll<Result<T, E>>
impl<T, E, F: From<E>> FromResidual<Result<!, E>> for Poll<Result<T, F>>
impl<T, E> Try for Poll<Option<Result<T, E>>>
impl<T, E, F: From<E>> FromResidual<Result<!, E>> for Poll<Option<Result<T, F>>>
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L13).
