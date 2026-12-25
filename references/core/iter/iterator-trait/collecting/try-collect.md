# `Iterator`: `try_collect`

```rust
fn try_collect<B>(&mut self) -> <Self::Item::Residual as Residual<B>>::TryType
where
    Self: Sized,
    Self::Item: Try<Residual: Residual<B>>,
    B: FromIterator<<Self::Item as Try>::Output>,
```

Provided. Nightly-only: `iterator_try_collect`.

Fallibly transforms an iterator into a collection, short circuiting if
a failure is encountered.

`try_collect()` is a variation of [`collect()`](collect.md) that allows fallible
conversions during collection. Its main use case is simplifying conversions from
iterators yielding [`Option<T>`](../../../option/option-enum/option-enum.md) into `Option<Collection<T>>`, or similarly for other [`Try`](../../../ops/early-return/try-trait/try-trait.md)
types (e.g. [`Result`](../../../result/result-enum/result-enum.md)).

Importantly, `try_collect()` doesn't require that the outer [`Try`](../../../ops/early-return/try-trait/try-trait.md) type also implements [`FromIterator`](../../from-iterator-trait.md);
only the inner type produced on `Try::Output` must implement it. Concretely,
this means that collecting into `ControlFlow<_, Vec<i32>>` is valid because `Vec<i32>` implements
[`FromIterator`](../../from-iterator-trait.md), even though [`ControlFlow`](../../../ops/early-return/control-flow-enum/control-flow-enum.md) doesn't.

Also, if a failure is encountered during `try_collect()`, the iterator is still valid and
may continue to be used, in which case it will continue iterating starting after the element that
triggered the failure. See the last example below for an example of how this works.

## Examples

Successfully collecting an iterator of `Option<i32>` into `Option<Vec<i32>>`:

```rust
#![feature(iterator_try_collect)]

let u = vec![Some(1), Some(2), Some(3)];
let v = u.into_iter().try_collect::<Vec<i32>>();
assert_eq!(v, Some(vec![1, 2, 3]));
```

Failing to collect in the same way:

```rust
#![feature(iterator_try_collect)]

let u = vec![Some(1), Some(2), None, Some(3)];
let v = u.into_iter().try_collect::<Vec<i32>>();
assert_eq!(v, None);
```

A similar example, but with `Result`:

```rust
#![feature(iterator_try_collect)]

let u: Vec<Result<i32, ()>> = vec![Ok(1), Ok(2), Ok(3)];
let v = u.into_iter().try_collect::<Vec<i32>>();
assert_eq!(v, Ok(vec![1, 2, 3]));

let u = vec![Ok(1), Ok(2), Err(()), Ok(3)];
let v = u.into_iter().try_collect::<Vec<i32>>();
assert_eq!(v, Err(()));
```

Finally, even [`ControlFlow`](../../../ops/early-return/control-flow-enum/control-flow-enum.md) works, despite the fact that it
doesn't implement [`FromIterator`](../../from-iterator-trait.md). Note also that the iterator can
continue to be used, even if a failure is encountered:

```rust
#![feature(iterator_try_collect)]

use core::ops::ControlFlow::{Break, Continue};

let u = [Continue(1), Continue(2), Break(3), Continue(4), Continue(5)];
let mut it = u.into_iter();

let v = it.try_collect::<Vec<_>>();
assert_eq!(v, Break(3));

let v = it.try_collect::<Vec<_>>();
assert_eq!(v, Continue(vec![4, 5]));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2161).
