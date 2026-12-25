# `ExactSizeIterator`: `is_empty`

```rust
fn is_empty(&self) -> bool
```

Provided. Nightly-only: `exact_size_is_empty`.

Returns `true` if the iterator is empty.

This method has a default implementation using
[`ExactSizeIterator::len()`](len.md), so you don't need to implement it yourself.

## Examples

Basic usage:

```rust
#![feature(exact_size_is_empty)]

let mut one_element = std::iter::once(0);
assert!(!one_element.is_empty());

assert_eq!(one_element.next(), Some(0));
assert!(one_element.is_empty());

assert_eq!(one_element.next(), None);
```

Source: [`exact_size.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/exact_size.rs#L148).
