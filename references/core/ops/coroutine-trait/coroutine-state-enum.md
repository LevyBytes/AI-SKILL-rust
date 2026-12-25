# `std::ops::CoroutineState` enum

```rust
pub enum CoroutineState<Y, R> {
    Yielded(Y),
    Complete(R),
}
```

`std::ops::CoroutineState`, also `core::ops::CoroutineState`. Nightly-only: `coroutine_trait`.

The result of a coroutine resumption.

This enum is returned from the `Coroutine::resume` method and indicates the
possible return values of a coroutine. Currently this corresponds to either
a suspension point (`Yielded`) or a termination point (`Complete`).

## Variants

**`Yielded`**: The coroutine suspended with a value.

This state indicates that a coroutine has been suspended, and typically
corresponds to a `yield` statement. The value provided in this variant
corresponds to the expression passed to `yield` and allows coroutines to
provide a value each time they yield.

**`Complete`**: The coroutine completed with a return value.

This state indicates that a coroutine has finished execution with the
provided value. Once a coroutine has returned `Complete` it is
considered a programmer error to call `resume` again.

## Trait implementations

```rust
impl<Y: Clone, R: Clone> Clone for CoroutineState<Y, R>
impl<Y: Copy, R: Copy> Copy for CoroutineState<Y, R>
impl<Y: PartialEq, R: PartialEq> StructuralPartialEq for CoroutineState<Y, R>
impl<Y: PartialEq, R: PartialEq> PartialEq for CoroutineState<Y, R>
impl<Y: PartialOrd, R: PartialOrd> PartialOrd for CoroutineState<Y, R>
impl<Y: Eq, R: Eq> Eq for CoroutineState<Y, R>
impl<Y: Ord, R: Ord> Ord for CoroutineState<Y, R>
impl<Y: Debug, R: Debug> Debug for CoroutineState<Y, R>
impl<Y: Hash, R: Hash> Hash for CoroutineState<Y, R>
```

Source: [`coroutine.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/coroutine.rs#L11).
