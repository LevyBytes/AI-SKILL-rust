# `std::iter::FusedIterator` trait

```rust
pub trait FusedIterator: Iterator
```

`std::iter::FusedIterator`, also `core::iter::FusedIterator`. Stable since 1.26.0.

An iterator that always continues to yield `None` when exhausted.

Calling next on a fused iterator that has returned `None` once is guaranteed
to return [`None`](../option/option-enum/option-enum.md) again. This trait should be implemented by all iterators
that behave this way because it allows optimizing [`Iterator::fuse()`](iterator-trait/adapting/fuse.md).

Note: In general, you should not use `FusedIterator` in generic bounds if
you need a fused iterator. Instead, you should just call [`Iterator::fuse()`](iterator-trait/adapting/fuse.md)
on the iterator. If the iterator is already fused, the additional [`Fuse`](adapter-types/fuse-struct.md)
wrapper will be a no-op with no performance penalty.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/marker.rs#L32).
