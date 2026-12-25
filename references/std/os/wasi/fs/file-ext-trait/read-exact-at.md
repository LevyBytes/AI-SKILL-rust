# `std::os::wasi::fs::FileExt`: `read_exact_at`

```rust
fn read_exact_at(&self, buf: &mut [u8], offset: u64) -> Result<()>
```

Provided. Nightly-only: `wasi_ext`.

Reads the exact number of byte required to fill `buf` from the given offset.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

Similar to [`Read::read_exact`](../../../../../alloc/io/read-trait/read-exact.md) but uses [`read_at`](read-at-vectored-and-into-buffer.md#read_at) instead of `read`.

## Errors

If this function encounters an error of the kind
[`io::ErrorKind::Interrupted`](../../../../../core/io/error-kind-enum/error-kind-enum.md) then the error is ignored and the operation
will continue.

If this function encounters an "end of file" before completely filling
the buffer, it returns an error of the kind [`io::ErrorKind::UnexpectedEof`](../../../../../core/io/error-kind-enum/error-kind-enum.md).
The contents of `buf` are unspecified in this case.

If any other read error is encountered then this function immediately
returns. The contents of `buf` are unspecified in this case.

[How many bytes were read when the function returns an error](../../../../../alloc/io/read-trait/read-exact.md#errors).

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs#L84).
