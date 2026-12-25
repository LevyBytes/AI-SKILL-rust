# `Intersperse` and `IntersperseWith`: iterators with separators

## `Intersperse` struct

```rust
pub struct Intersperse<I: Iterator>
where
    I::Item: Clone,
{ /* private fields */ }
```

`std::iter::Intersperse`, also `core::iter::Intersperse`. Nightly-only: `iter_intersperse`.

An iterator adapter that places a separator between all elements.

This `struct` is created by [`Iterator::intersperse`](../iterator-trait/adapting/intersperse.md). See its documentation
for more information.

### Trait implementations

```rust
impl<I: Debug + Iterator> Debug for Intersperse<I> where I::Item: Clone + Debug
impl<I: Clone + Iterator> Clone for Intersperse<I> where I::Item: Clone + Clone
impl<I> Iterator for Intersperse<I> where I: Iterator, I::Item: Clone
```

## `IntersperseWith` struct

```rust
pub struct IntersperseWith<I, G>
where
    I: Iterator,
{ /* private fields */ }
```

`std::iter::IntersperseWith`, also `core::iter::IntersperseWith`. Nightly-only: `iter_intersperse`.

An iterator adapter that places a separator between all elements.

This `struct` is created by [`Iterator::intersperse_with`](../iterator-trait/adapting/intersperse-with.md). See its
documentation for more information.

### Trait implementations

```rust
impl<I, G> Debug for IntersperseWith<I, G> where I: Iterator + Debug, I::Item: Debug, G: Debug
impl<I, G> Clone for IntersperseWith<I, G> where I: Iterator + Clone, I::Item: Clone, G: Clone
impl<I, G> Iterator for IntersperseWith<I, G> where I: Iterator, G: FnMut() -> I::Item
```

Source: [`intersperse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/intersperse.rs#L9).
