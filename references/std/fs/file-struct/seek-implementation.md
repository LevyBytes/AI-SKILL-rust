# `File`: its implementation of `Seek`

```rust
impl Seek for &File {
    fn seek(&mut self, pos: SeekFrom) -> Result<u64>;
    fn stream_len(&mut self) -> Result<u64>;
}
```

Stable since 1.0.0.

## `seek`

Seek to an offset, in bytes in a file.

See [`Seek::seek`](../../../core/io/seek-trait/seek-seek-relative-and-rewind.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `lseek64` function on Unix
and the `SetFilePointerEx` function on Windows. Note that this [may
change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

## `stream_len`

Returns the length of this file (in bytes).

See [`Seek::stream_len`](../../../core/io/seek-trait/stream-len.md) docs for more info.

### Platform-specific behavior

This function currently corresponds to the `statx` function on Linux
(with fallbacks) and the `GetFileSizeEx` function on Windows. Note that
this [may change in the future](../../io/platform-specific-behavior.md#platform-specific-behavior).

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1457).
