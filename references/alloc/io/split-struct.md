# `std::io::Split` struct

```rust
pub struct Split<B> { /* private fields */ }
```

`std::io::Split`, also `alloc::io::Split`. Stable since 1.0.0.

An iterator over the contents of an instance of `BufRead` split on a
particular byte.

This struct is generally created by calling [`split`](buf-read-trait/split.md) on a `BufRead`.
Please see the documentation of [`split`](buf-read-trait/split.md) for more details.

## Trait implementations

```rust
impl<B: Debug> Debug for Split<B>
impl<B: BufRead> Iterator for Split<B>
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/util.rs#L409).
