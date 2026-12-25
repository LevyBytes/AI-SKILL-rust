# `std::io::PipeWriter` struct and `try_clone`

```rust
pub struct PipeWriter(/* private fields */);
```

`std::io::PipeWriter`. Stable since 1.87.0.

Write end of an anonymous pipe.

## `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl PipeWriter`. Stable since 1.87.0.

Creates a new `PipeWriter` instance that shares the same underlying file description.

### Examples

```rust,no_run
# fn main() -> std::io::Result<()> {
use std::process::Command;
use std::io::{pipe, Read};
let (mut reader, writer) = pipe()?;

// Spawn a process that writes to stdout and stderr.
let mut peer = Command::new("bash")
    .args([
        "-c",
        "echo -n foo\n\
         echo -n bar >&2"
    ])
    .stdout(writer.try_clone()?)
    .stderr(writer)
    .spawn()?;

// Read and check the result.
let mut msg = String::new();
reader.read_to_string(&mut msg)?;
assert_eq!(&msg, "foobar");

peer.wait()?;
# Ok(())
# }
```

## Trait implementations

```rust
impl Debug for PipeWriter
impl Write for &PipeWriter
impl Write for PipeWriter
impl AsHandle for PipeWriter
impl From<PipeWriter> for OwnedHandle
impl From<OwnedHandle> for PipeWriter
impl AsRawHandle for PipeWriter
impl FromRawHandle for PipeWriter
impl IntoRawHandle for PipeWriter
impl AsRawFd for PipeWriter
impl FromRawFd for PipeWriter
impl IntoRawFd for PipeWriter
impl AsFd for PipeWriter
impl From<PipeWriter> for OwnedFd
impl From<OwnedFd> for PipeWriter
impl From<PipeWriter> for Stdio
```

Source: [`pipe.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/pipe.rs#L95).
