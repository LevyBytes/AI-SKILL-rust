# `std::ops::ControlFlow` enum

`std::ops::ControlFlow`, also `core::ops::ControlFlow`.

```rust
#[must_use]
pub enum ControlFlow<B, C = ()> {
    Continue(C),
    Break(B),
}
```

Stable since 1.55.0.

Used to tell an operation whether it should exit early or go on as usual.

This is used when exposing things (like graph traversals or visitors) where
you want the user to be able to choose whether to exit early.
Having the enum makes it clearer -- no more wondering "wait, what did `false`
mean again?" -- and allows including a value.

Similar to [`Option`](../../../option/option-enum/option-enum.md) and [`Result`](../../../result/result-enum/result-enum.md), this enum can be used with the `?` operator
to return immediately if the `Break` variant is present or otherwise continue normally
with the value inside the `Continue` variant.

## Examples

Early-exiting from [`Iterator::try_for_each`](../../../iter/iterator-trait/folding/try-for-each.md):

```rust
use std::ops::ControlFlow;

let r = (2..100).try_for_each(|x| {
    if 403 % x == 0 {
        return ControlFlow::Break(x)
    }

    ControlFlow::Continue(())
});
assert_eq!(r, ControlFlow::Break(13));
```

A basic tree traversal:

The full example is in [control-flow-enum-example.rs](../../../../../assets/core/control-flow-enum-example.rs), 45 lines.

## Variants

- **`Continue`**: Move on to the next phase of the operation as normal.
- **`Break`**: Exit the operation without running subsequent phases.

## Trait implementations

```rust
impl<B: Clone, C: Clone> Clone for ControlFlow<B, C>
impl<B: PartialEq, C: PartialEq> StructuralPartialEq for ControlFlow<B, C>
impl<B: PartialEq, C: PartialEq> PartialEq for ControlFlow<B, C>
impl<B: Eq, C: Eq> Eq for ControlFlow<B, C>
impl<B: Copy, C: Copy> Copy for ControlFlow<B, C>
impl<B: Debug, C: Debug> Debug for ControlFlow<B, C>
impl<B: Hash, C: Hash> Hash for ControlFlow<B, C>
impl<B, C> Try for ControlFlow<B, C>
impl<B, C> FromResidual<ControlFlow<B, !>> for ControlFlow<B, C>
impl<B, C> Residual<C> for ControlFlow<B, !>
```

Source: [`control_flow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/control_flow.rs#L89).
