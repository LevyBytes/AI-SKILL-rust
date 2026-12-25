# `std::os::unix::fs::FileExt`: `write_at` and `write_vectored_at`

## `write_at`

```rust
fn write_at(&self, buf: &[u8], offset: u64) -> Result<usize>
```

Required. Stable since 1.15.0.

Writes a number of bytes starting from a given offset.

Returns the number of bytes written.

The offset is relative to the start of the file and thus independent
from the current cursor.

The current file cursor is not affected by this function.

When writing beyond the end of the file, the file is appropriately
extended and the intermediate bytes are initialized with the value 0.

Note that similar to [`File::write`](../../../../fs/file-struct/file-struct.md), it is not an error to return a
short write.

### Bug

On some systems, `write_at` utilises [`pwrite64`](https://man7.org/linux/man-pages/man2/pwrite.2.html) to write to files.
However, this syscall has a [bug](https://man7.org/linux/man-pages/man2/pwrite.2.html#BUGS) where files opened with the `O_APPEND`
flag fail to respect the offset parameter, always appending to the end
of the file instead.

It is possible to inadvertently set this flag, like in the example below.
Therefore, it is important to be vigilant while changing options to mitigate
unexpected behavior.

```rust,ignore
use std::fs::File;
use std::io;
use std::os::unix::prelude::FileExt;

fn main() -> io::Result<()> {
    // Open a file with the append option (sets the `O_APPEND` flag)
    let file = File::options().append(true).open("foo.txt")?;

    // We attempt to write at offset 10; instead appended to EOF
    file.write_at(b"sushi", 10)?;

    // foo.txt is 5 bytes long instead of 15
    Ok(())
}
```

### Examples

```rust,ignore
use std::fs::File;
use std::io;
use std::os::unix::prelude::FileExt;

fn main() -> io::Result<()> {
    let file = File::create("foo.txt")?;

    // We now write at the offset 10.
    file.write_at(b"sushi", 10)?;
    Ok(())
}
```

## `write_vectored_at`

```rust
fn write_vectored_at(&self, bufs: &[IoSlice<'_>], offset: u64) -> Result<usize>
```

Provided. Nightly-only: `unix_file_vectored_at`.

Like `write_at`, except that it writes from a slice of buffers.

Data is copied from each buffer in order, with the final buffer read
from possibly being only partially consumed. This method must behave as
a call to `write_at` with the buffers concatenated would.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L292).
