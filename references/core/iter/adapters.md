# `std::iter`: iterator adapters

## Adapters

Functions which take an [`Iterator`](iterator-trait/iterator-trait-and-item.md) and return another [`Iterator`](iterator-trait/iterator-trait-and-item.md) are
often called 'iterator adapters', as they're a form of the 'adapter
pattern'.

Common iterator adapters include [`map`](iterator-trait/adapting/map.md), [`take`](iterator-trait/adapting/take.md), and [`filter`](iterator-trait/adapting/filter.md).
For more, see their documentation.

If an iterator adapter panics, the iterator will be in an unspecified (but
memory safe) state.  This state is also not guaranteed to stay the same
across versions of Rust, so you should avoid relying on the exact values
returned by an iterator which panicked.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
