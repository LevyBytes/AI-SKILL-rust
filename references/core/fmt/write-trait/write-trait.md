# `std::fmt::Write` trait

`std::fmt::Write`, also `core::fmt::Write`.

```rust
pub trait Write
```

Stable since 1.0.0.

A trait for writing or formatting into Unicode-accepting buffers or streams.

This trait only accepts UTF-8–encoded data and is not [flushable](../../io/write-trait/flush.md). If you only
want to accept Unicode and you don't need flushing, you should implement this trait;
otherwise you should implement [`std::io::Write`](../../io/write-trait/write-trait.md).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L123).
