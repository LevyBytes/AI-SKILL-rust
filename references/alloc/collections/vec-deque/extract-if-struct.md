# `std::collections::vec_deque::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `retain_mut` or `extract_if().for_each(drop)` to remove and discard elements"]
pub struct ExtractIf<'a, T, F, A: Allocator = Global> { /* private fields */ }
```

`std::collections::vec_deque::ExtractIf`, also `alloc::collections::vec_deque::ExtractIf`. Nightly-only: `vec_deque_extract_if`.

An iterator which uses a closure to determine if an element should be removed.

This struct is created by [`VecDeque::extract_if`](vec-deque-struct/removing-elements/extract-if.md).
See its documentation for more.

## Example

```rust
#![feature(vec_deque_extract_if)]

use std::collections::vec_deque::ExtractIf;
use std::collections::vec_deque::VecDeque;

let mut v = VecDeque::from([0, 1, 2]);
let iter: ExtractIf<'_, _, _> = v.extract_if(.., |x| *x % 2 == 0);
```

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<'a, T, F, A: Allocator> ExtractIf<'a, T, F, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## Trait implementations

```rust
impl<T, F, A: Allocator> Iterator for ExtractIf<'_, T, F, A> where F: FnMut(&mut T) -> bool
impl<T, F, A: Allocator> Drop for ExtractIf<'_, T, F, A>
impl<T, F, A> Debug for ExtractIf<'_, T, F, A> where T: Debug, A: Allocator
```

Source: [`extract_if.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/extract_if.rs#L26).
