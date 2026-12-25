# `std::io::Lines` struct

```rust
pub struct Lines<B> { /* private fields */ }
```

`std::io::Lines`, also `alloc::io::Lines`. Stable since 1.0.0.

An iterator over the lines of an instance of [`BufRead`](buf-read-trait/buf-read-trait.md).

This struct is generally created by calling [`lines`](buf-read-trait/lines.md) on a [`BufRead`](buf-read-trait/buf-read-trait.md).
Please see the documentation of [`lines`](buf-read-trait/lines.md) for more details.

## Trait implementations

```rust
impl<B: Debug> Debug for Lines<B>
impl<B: BufRead> Iterator for Lines<B>
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/util.rs#L446).
