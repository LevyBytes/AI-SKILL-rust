# `std::io::Bytes` struct

```rust
pub struct Bytes<R> { /* private fields */ }
```

`std::io::Bytes`, also `alloc::io::Bytes`. Stable since 1.0.0.

An iterator over `u8` values of a reader.

This struct is generally created by calling [`bytes`](read-trait/bytes.md) on a reader.
Please see the documentation of [`bytes`](read-trait/bytes.md) for more details.

## Trait implementations

```rust
impl<R: Debug> Debug for Bytes<R>
impl<R: Read> Iterator for Bytes<R>
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/util.rs#L336).
