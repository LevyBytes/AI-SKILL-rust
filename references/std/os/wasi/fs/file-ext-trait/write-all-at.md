# `std::os::wasi::fs::FileExt`: `write_all_at`

```rust
fn write_all_at(&self, buf: &[u8], offset: u64) -> Result<()>
```

Provided. Nightly-only: `wasi_ext`.

Attempts to write an entire buffer starting from a given offset.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

This method will continuously call [`write_at`](write-at-and-write-vectored-at.md#write_at) until there is no more data
to be written or an error of non-[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind is
returned. This method will not return until the entire buffer has been
successfully written or such an error occurs. The first error that is
not of [`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind generated from this method will be
returned.

## Errors

This function will return the first error of
non-[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) kind that [`write_at`](write-at-and-write-vectored-at.md#write_at) returns.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs#L152).
