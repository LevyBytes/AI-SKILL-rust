# `File`: its implementation of `Read`

```rust
impl Read for &File {
    fn read(&mut self, buf: &mut [u8]) -> Result<usize>;
    fn read_vectored(&mut self, bufs: &mut [IoSliceMut<'_>]) -> Result<usize>;
    fn is_read_vectored(&self) -> bool;
}
```

Stable since 1.0.0.

## `read`

Reads some bytes from the file.

See [`Read::read`](../../../alloc/io/read-trait/read.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `read` function on Unix and
the `NtReadFile` function on Windows. Note that this [may change in
the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `read_vectored`

Like `read`, except that it reads into a slice of buffers.

See [`Read::read_vectored`](../../../alloc/io/read-trait/read-vectored-and-is-read-vectored.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `readv` function on Unix and
falls back to the `read` implementation on Windows. Note that this
[may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `is_read_vectored`

Determines if `File` has an efficient `read_vectored` implementation.

See [`Read::is_read_vectored`](../../../alloc/io/read-trait/read-vectored-and-is-read-vectored.md) docs for more info.

### Platform-specific behavior

This function currently returns `true` on Unix and `false` on Windows.
Note that this [may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1325).
