# `Read`: filling several buffers with `read_vectored` and `is_read_vectored`

## `read_vectored`

```rust
fn read_vectored(&mut self, bufs: &mut [IoSliceMut<'_>]) -> Result<usize>
```

Provided. Stable since 1.36.0.

Like `read`, except that it reads into a slice of buffers.

Data is copied to fill each buffer in order, with the final buffer
written to possibly being only partially filled. This method must
behave equivalently to a single call to `read` with concatenated
buffers.

The default implementation calls `read` with either the first nonempty
buffer provided, or an empty one if none exists.

## `is_read_vectored`

```rust
fn is_read_vectored(&self) -> bool
```

Provided. Nightly-only: `can_vector`.

Determines if this `Read`er has an efficient `read_vectored`
implementation.

If a `Read`er does not override the default `read_vectored`
implementation, code using it may want to avoid the method all together
and coalesce writes into a single buffer for higher performance.

The default implementation returns `false`.

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L182).
