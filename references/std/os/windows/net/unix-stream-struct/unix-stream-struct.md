# `std::os::windows::net::UnixStream` struct

`std::os::windows::net::UnixStream`.

```rust
pub struct UnixStream(/* private fields */);
```

Nightly-only: `windows_unix_domain_sockets`.

A Unix stream socket.

Under Windows, it will only work starting from Windows 10 17063.

## Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut stream = UnixStream::connect("/path/to/my/socket")?;
    stream.write_all(b"hello world")?;
    let mut response = String::new();
    stream.read_to_string(&mut response)?;
    println!("{response}");
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for UnixStream
impl Read for UnixStream
impl<'a> Read for &'a UnixStream
impl Write for UnixStream
impl<'a> Write for &'a UnixStream
impl AsSocket for UnixStream
impl AsRawSocket for UnixStream
impl FromRawSocket for UnixStream
impl IntoRawSocket for UnixStream
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L39).
