# `Read::read` method

```rust
fn read(&mut self, buf: &mut [u8]) -> Result<usize>
```

Provided. Stable since 1.0.0.

Pull some bytes from this source into the specified buffer, returning
how many bytes were read.

This function does not provide any guarantees about whether it blocks
waiting for data, but if an object needs to block for a read and cannot,
it will typically signal this via an [`Err`](../../../core/result/result-enum/result-enum.md) return value.

If the return value of this method is [`Ok(n)`](../../../core/result/result-enum/result-enum.md), then implementations must
guarantee that `0 <= n <= buf.len()`. A nonzero `n` value indicates
that the buffer `buf` has been filled in with `n` bytes of data from this
source. If `n` is `0`, then it can indicate one of two scenarios:

1. This reader has reached its "end of file" and will likely no longer
   be able to produce bytes. Note that this does not mean that the
   reader will *always* no longer be able to produce bytes. As an example,
   on Linux, this method will call the `recv` syscall for a `TcpStream`,
   where returning zero indicates the connection was shut down correctly. While
   for `File`, it is possible to reach the end of file and get zero as result,
   but if more data is appended to the file, future calls to `read` will return
   more data.
2. The buffer specified was 0 bytes in length.

It is not an error if the returned value `n` is smaller than the buffer size,
even when the reader is not at the end of the stream yet.
This may happen for example because fewer bytes are actually available right now
(e. g. being close to end-of-file) or because read() was interrupted by a signal.

As this trait is safe to implement, callers in unsafe code cannot rely on
`n <= buf.len()` for safety.
Extra care needs to be taken when `unsafe` functions are used to access the read bytes.
Callers have to ensure that no unchecked out-of-bounds accesses are possible even if
`n > buf.len()`.

*Implementations* of this method can make no assumptions about the contents of `buf` when
this function is called. It is recommended that implementations only write data to `buf`
instead of reading its contents.

Correspondingly, however, *callers* of this method in unsafe code must not assume
any guarantees about how the implementation uses `buf`. The trait is safe to implement,
so it is possible that the code that's supposed to write to the buffer might also read
from it. It is your responsibility to make sure that `buf` is initialized
before calling `read`. Calling `read` with an uninitialized `buf` (of the kind one
obtains via [`MaybeUninit<T>`](../../../core/mem/maybe-uninit-union/maybe-uninit-union.md)) is not safe, and can lead to undefined behavior.

## Errors

If this function encounters any form of I/O or other error, an error
variant will be returned. If an error is returned then it must be
guaranteed that no bytes were read.

An error of the [`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md) kind is non-fatal and the read
operation should be retried if there is nothing else to do.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // read up to 10 bytes
    let n = f.read(&mut buffer[..])?;

    println!("The bytes: {:?}", &buffer[..n]);
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L167).
