# `std::io::Cursor` struct

`std::io::Cursor`, also `core::io::Cursor`.

```rust
pub struct Cursor<T> { /* private fields */ }
```

Stable since 1.0.0.

A `Cursor` wraps an in-memory buffer and provides it with a
[`Seek`](../seek-trait/seek-trait.md) implementation.

`Cursor`s are used with in-memory buffers, anything implementing
[`AsRef<[u8]>`](../../convert/as-ref-trait/as-ref-trait-and-method.md), to allow them to implement [`Read`](../../../alloc/io/read-trait/read-trait.md) and/or [`Write`](../write-trait/write-trait.md),
allowing these buffers to be used anywhere you might use a reader or writer
that does actual I/O.

The standard library implements some I/O traits on various types which
are commonly used as a buffer, like [`Cursor<Vec<u8>>`](../../../alloc/vec/vec-struct/vec-struct.md) and
[`Cursor<&[u8]>`](../../slice/slice-module.md).

## Examples

We may want to write bytes to a [`File`](../../../std/fs/file-struct/file-struct.md) in our production
code, but use an in-memory buffer in our tests. We can do this with
`Cursor`:

The full example is in [cursor-struct-example.rs](../../../../assets/core/cursor-struct-example.rs), 41 lines. It is marked `no_run` upstream.

## Trait implementations

```rust
impl<T: Debug> Debug for Cursor<T>
impl<T: Default> Default for Cursor<T>
impl<T: Eq> Eq for Cursor<T>
impl<T: PartialEq> StructuralPartialEq for Cursor<T>
impl<T: PartialEq> PartialEq for Cursor<T>
impl<T> Clone for Cursor<T> where T: Clone
impl Write for Cursor<&mut [u8]>
impl<const N: usize> Write for Cursor<[u8; N]>
impl<T> Seek for Cursor<T> where T: AsRef<[u8]>
```

Source: [`cursor.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/cursor.rs#L75).
