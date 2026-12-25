# `Option`: `into_flat_iter` and the `OptionFlatten` iterator

## `into_flat_iter`

```rust
pub fn into_flat_iter(self) -> OptionFlatten<T::IntoIter>
```

`impl<T: IntoIterator> Option<T>`. Nightly-only: `option_into_flat_iter`.

Transforms an optional iterator into an iterator.

If `self` is `None`, the resulting iterator is empty.
Otherwise, an iterator is made from the `Some` value and returned.

### Examples

```rust
#![feature(option_into_flat_iter)]

let o1 = Some([1, 2]);
let o2 = None::<&[usize]>;

assert_eq!(o1.into_flat_iter().collect::<Vec<_>>(), [1, 2]);
assert_eq!(o2.into_flat_iter().collect::<Vec<_>>(), Vec::<&usize>::new());
```

## `OptionFlatten` struct

```rust
pub struct OptionFlatten<A> { /* private fields */ }
```

`std::option::OptionFlatten`, also `core::option::OptionFlatten`. Nightly-only: `option_into_flat_iter`.

The iterator produced by [`Option::into_flat_iter`](#into_flat_iter). See its documentation for more.

### Trait implementations

```rust
impl<A: Clone> Clone for OptionFlatten<A>
impl<A: Debug> Debug for OptionFlatten<A>
impl<A: Iterator> Iterator for OptionFlatten<A>
impl<A: DoubleEndedIterator> DoubleEndedIterator for OptionFlatten<A>
impl<A: ExactSizeIterator> ExactSizeIterator for OptionFlatten<A>
impl<A: FusedIterator> FusedIterator for OptionFlatten<A>
impl<A: TrustedLen> TrustedLen for OptionFlatten<A>
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2089).
