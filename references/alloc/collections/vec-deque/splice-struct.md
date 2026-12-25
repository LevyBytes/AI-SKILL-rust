# `std::collections::vec_deque::Splice` struct

```rust
pub struct Splice<'a, I: Iterator + 'a, A: Allocator + 'a = Global> { /* private fields */ }
```

`std::collections::vec_deque::Splice`, also `alloc::collections::vec_deque::Splice`. Nightly-only: `deque_extend_front`.

A splicing iterator for `VecDeque`.

This struct is created by [`VecDeque::splice()`](vec-deque-struct/adding-elements/splice.md).
See its documentation for more.

## Example

```rust
# #![feature(deque_extend_front)]
# use std::collections::VecDeque;

let mut v = VecDeque::from(vec![0, 1, 2]);
let new = [7, 8];
let iter: std::collections::vec_deque::Splice<'_, _> = v.splice(1.., new);
```

## Trait implementations

```rust
impl<'a, I: Debug + Iterator + 'a, A: Debug + Allocator + 'a> Debug for Splice<'a, I, A> where I::Item: Debug
impl<I: Iterator, A: Allocator> Iterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> DoubleEndedIterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> ExactSizeIterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> Drop for Splice<'_, I, A>
```

Source: [`splice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/splice.rs#L24).
