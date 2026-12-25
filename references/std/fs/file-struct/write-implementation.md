# `File`: its implementation of `Write`

```rust
impl Write for &File {
    fn write(&mut self, buf: &[u8]) -> Result<usize>;
    fn write_vectored(&mut self, bufs: &[IoSlice<'_>]) -> Result<usize>;
    fn is_write_vectored(&self) -> bool;
    fn flush(&mut self) -> Result<()>;
}
```

Stable since 1.0.0.

## `write`

Writes some bytes to the file.

See [`Write::write`](../../../core/io/write-trait/write.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `write` function on Unix and
the `NtWriteFile` function on Windows. Note that this [may change in
the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `write_vectored`

Like `write`, except that it writes into a slice of buffers.

See [`Write::write_vectored`](../../../core/io/write-trait/write-vectored-and-is-write-vectored.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `writev` function on Unix
and falls back to the `write` implementation on Windows. Note that this
[may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `is_write_vectored`

Determines if `File` has an efficient `write_vectored` implementation.

See [`Write::is_write_vectored`](../../../core/io/write-trait/write-vectored-and-is-write-vectored.md) docs for more info.

### Platform-specific behavior

This function currently returns `true` on Unix and `false` on Windows.
Note that this [may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `flush`

Flushes the file, ensuring that all intermediately buffered contents
reach their destination.

See [`Write::flush`](../../../core/io/write-trait/flush.md) docs for more info.

### Platform-specific behavior

Since a `File` structure doesn't contain any buffers, this function is
currently a no-op on Unix and Windows. Note that this [may change in
the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1393).
