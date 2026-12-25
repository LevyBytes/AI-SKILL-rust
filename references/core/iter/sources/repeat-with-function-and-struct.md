# `std::iter::repeat_with` and `RepeatWith`: endless calls of a closure

## `repeat_with`

```rust
pub fn repeat_with<A, F: FnMut() -> A>(repeater: F) -> RepeatWith<F>
```

`std::iter::repeat_with`, also `core::iter::repeat_with`. Stable since 1.28.0.

Creates a new iterator that repeats elements of type `A` endlessly by
applying the provided closure, the repeater, `F: FnMut() -> A`.

The `repeat_with()` function calls the repeater over and over again.

Infinite iterators like `repeat_with()` are often used with adapters like
[`Iterator::take()`](../iterator-trait/adapting/take.md), in order to make them finite.

If the element type of the iterator you need implements [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md), and
it is OK to keep the source element in memory, you should instead use
the [`repeat()`](repeat-function.md) function.

An iterator produced by `repeat_with()` is not a [`DoubleEndedIterator`](../double-ended-iterator-trait/double-ended-iterator-trait.md).
If you need `repeat_with()` to return a [`DoubleEndedIterator`](../double-ended-iterator-trait/double-ended-iterator-trait.md),
please open a GitHub issue explaining your use case.

### Examples

Basic usage:

```rust
use std::iter;

// let's assume we have some value of a type that is not `Clone`
// or which we don't want to have in memory just yet because it is expensive:
#[derive(PartialEq, Debug)]
struct Expensive;

// a particular value forever:
let mut things = iter::repeat_with(|| Expensive);

assert_eq!(Some(Expensive), things.next());
assert_eq!(Some(Expensive), things.next());
assert_eq!(Some(Expensive), things.next());
assert_eq!(Some(Expensive), things.next());
assert_eq!(Some(Expensive), things.next());
```

Using mutation and going finite:

```rust
use std::iter;

// From the zeroth to the third power of two:
let mut curr = 1;
let mut pow2 = iter::repeat_with(|| { let tmp = curr; curr *= 2; tmp })
                    .take(4);

assert_eq!(Some(1), pow2.next());
assert_eq!(Some(2), pow2.next());
assert_eq!(Some(4), pow2.next());
assert_eq!(Some(8), pow2.next());

// ... and now we're done
assert_eq!(None, pow2.next());
```

## `RepeatWith` struct

```rust
pub struct RepeatWith<F> { /* private fields */ }
```

`std::iter::RepeatWith`, also `core::iter::RepeatWith`. Stable since 1.28.0.

An iterator that repeats elements of type `A` endlessly by
applying the provided closure `F: FnMut() -> A`.

This `struct` is created by the [`repeat_with()`](#repeat_with) function.
See its documentation for more.

### Trait implementations

```rust
impl<F: Copy> Copy for RepeatWith<F>
impl<F: Clone> Clone for RepeatWith<F>
impl<F> Debug for RepeatWith<F>
impl<A, F: FnMut() -> A> Iterator for RepeatWith<F>
impl<A, F: FnMut() -> A> FusedIterator for RepeatWith<F>
impl<A, F: FnMut() -> A> TrustedLen for RepeatWith<F>
```

Source: [`repeat_with.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/repeat_with.rs#L66).
