# `std::iter::Repeat` struct

```rust
pub struct Repeat<A> { /* private fields */ }
```

`std::iter::Repeat`, also `core::iter::Repeat`. Stable since 1.0.0.

An iterator that repeats an element endlessly.

This `struct` is created by the [`repeat()`](repeat-function.md) function. See its documentation for more.

## `Iterator` for `Repeat<A>`

```rust
impl<A: Clone> Iterator for Repeat<A> {
    fn last(self) -> Option<A>;
    fn count(self) -> usize;
}
```

Stable since 1.0.0.

### `last`

Consumes the iterator and panics.

#### Panics

This method always panics because `Repeat` is infinite.

### `count`

Consumes the iterator and panics.

#### Panics

This method always panics because `Repeat` is infinite.

## Trait implementations

```rust
impl<A: Clone> Clone for Repeat<A>
impl<A: Debug> Debug for Repeat<A>
impl<A: Clone> Iterator for Repeat<A>
impl<A: Clone> DoubleEndedIterator for Repeat<A>
impl<A: Clone> FusedIterator for Repeat<A>
impl<A: Clone> TrustedLen for Repeat<A>
```

Source: [`repeat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/repeat.rs#L73).
