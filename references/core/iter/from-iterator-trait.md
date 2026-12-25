# `std::iter::FromIterator` trait

```rust
pub trait FromIterator<T>: Sized
```

`std::iter::FromIterator`, also `core::iter::FromIterator`. Stable since 1.0.0.

Conversion from an [`Iterator`](iterator-trait/iterator-trait-and-item.md).

By implementing `FromIterator` for a type, you define how it will be
created from an iterator. This is common for types which describe a
collection of some kind.

If you want to create a collection from the contents of an iterator, the
[`Iterator::collect()`](iterator-trait/collecting/collect.md) method is preferred. However, when you need to
specify the container type, [`FromIterator::from_iter()`](#from_iter) can be more
readable than using a turbofish (e.g. `::<Vec<_>>()`). See the
[`Iterator::collect()`](iterator-trait/collecting/collect.md) documentation for more examples of its use.

See also: [`IntoIterator`](into-iterator-trait.md).

## Examples

Basic usage:

```rust
let five_fives = std::iter::repeat(5).take(5);

let v = Vec::from_iter(five_fives);

assert_eq!(v, vec![5, 5, 5, 5, 5]);
```

Using [`Iterator::collect()`](iterator-trait/collecting/collect.md) to implicitly use `FromIterator`:

```rust
let five_fives = std::iter::repeat(5).take(5);

let v: Vec<i32> = five_fives.collect();

assert_eq!(v, vec![5, 5, 5, 5, 5]);
```

Using [`FromIterator::from_iter()`](#from_iter) as a more readable alternative to
[`Iterator::collect()`](iterator-trait/collecting/collect.md):

```rust
use std::collections::VecDeque;
let first = (0..10).collect::<VecDeque<i32>>();
let second = VecDeque::from_iter(0..10);

assert_eq!(first, second);
```

Implementing `FromIterator` for your type:

The full example is in [from-iterator-trait-example.rs](../../../assets/core/from-iterator-trait-example.rs), 43 lines.

## `from_iter`

```rust
fn from_iter<I: IntoIterator<Item = T>>(iter: I) -> Self
```

Required. Stable since 1.0.0.

Creates a value from an iterator.

See the [module-level documentation](iter-module-and-organization.md) for more.

### Examples

```rust
let five_fives = std::iter::repeat(5).take(5);

let v = Vec::from_iter(five_fives);

assert_eq!(v, vec![5, 5, 5, 5, 5]);
```

Source: [`collect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/collect.rs#L134).
