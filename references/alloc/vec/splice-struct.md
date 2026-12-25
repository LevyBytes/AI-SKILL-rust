# `std::vec::Splice` struct

```rust
pub struct Splice<'a, I: Iterator + 'a, A: Allocator + 'a = Global> { /* private fields */ }
```

`std::vec::Splice`, also `alloc::vec::Splice`. Stable since 1.21.0.

A splicing iterator for `Vec`.

This struct is created by [`Vec::splice()`](vec-struct/adding-elements/splice.md).
See its documentation for more.

## Example

```rust
let mut v = vec![0, 1, 2];
let new = [7, 8];
let iter: std::vec::Splice<'_, _> = v.splice(1.., new);
```

## Trait implementations

```rust
impl<'a, I: Debug + Iterator + 'a, A: Debug + Allocator + 'a> Debug for Splice<'a, I, A> where I::Item: Debug
impl<I: Iterator, A: Allocator> Iterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> DoubleEndedIterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> ExactSizeIterator for Splice<'_, I, A>
impl<I: Iterator, A: Allocator> Drop for Splice<'_, I, A>
```

Source: [`splice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/splice.rs#L20).
