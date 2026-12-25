# `Iterator`: `try_reduce`

```rust
fn try_reduce<R>(
    &mut self,
    f: impl FnMut(Self::Item, Self::Item) -> R,
) -> <R::Residual as Residual<Option<R::Output>>>::TryType
where
    Self: Sized,
    R: Try<Output = Self::Item, Residual: Residual<Option<Self::Item>>>,
```

Provided. Nightly-only: `iterator_try_reduce`; const is nightly-only: `const_iter`.

Reduces the elements to a single one by repeatedly applying a reducing operation. If the
closure returns a failure, the failure is propagated back to the caller immediately.

The return type of this method depends on the return type of the closure. If the closure
returns `Result<Self::Item, E>`, then this function will return `Result<Option<Self::Item>, E>`. If the closure returns `Option<Self::Item>`, then this function will return
`Option<Option<Self::Item>>`.

When called on an empty iterator, this function will return either `Some(None)` or
`Ok(None)` depending on the type of the provided closure.

For iterators with at least one element, this is essentially the same as calling
[`try_fold()`](try-fold.md) with the first element of the iterator as the initial accumulator value.

## Examples

Safely calculate the sum of a series of numbers:

```rust
#![feature(iterator_try_reduce)]

let numbers: Vec<usize> = vec![10, 20, 5, 23, 0];
let sum = numbers.into_iter().try_reduce(|x, y| x.checked_add(y));
assert_eq!(sum, Some(Some(58)));
```

Determine when a reduction short circuited:

```rust
#![feature(iterator_try_reduce)]

let numbers = vec![1, 2, 3, usize::MAX, 4, 5];
let sum = numbers.into_iter().try_reduce(|x, y| x.checked_add(y));
assert_eq!(sum, None);
```

Determine when a reduction was not performed because there are no elements:

```rust
#![feature(iterator_try_reduce)]

let numbers: Vec<usize> = Vec::new();
let sum = numbers.into_iter().try_reduce(|x, y| x.checked_add(y));
assert_eq!(sum, Some(None));
```

Use a [`Result`](../../../result/result-enum/result-enum.md) instead of an [`Option`](../../../option/option-enum/option-enum.md):

```rust
#![feature(iterator_try_reduce)]

let numbers = vec!["1", "2", "3", "4", "5"];
let max: Result<Option<_>, <usize as std::str::FromStr>::Err> =
    numbers.into_iter().try_reduce(|x, y| {
        if x.parse::<usize>()? > y.parse::<usize>()? { Ok(x) } else { Ok(y) }
    });
assert_eq!(max, Ok(Some("5")));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2768).
