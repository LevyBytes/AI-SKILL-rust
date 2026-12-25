# `SocketAncillary`: `add_fds` and `add_creds`

## `add_fds`

```rust
pub fn add_fds(&mut self, fds: &[RawFd]) -> bool
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Add file descriptors to the ancillary data.

The function returns `true` if there was enough space in the buffer.
If there was not enough space then no file descriptors was appended.
Technically, that means this operation adds a control message with the level `SOL_SOCKET`
and type `SCM_RIGHTS`.

### Example

```rust,ignore
#![feature(unix_socket_ancillary_data)]
use std::os::unix::net::{UnixStream, SocketAncillary};
use std::os::unix::io::AsRawFd;
use std::io::IoSlice;

fn main() -> std::io::Result<()> {
    let sock = UnixStream::connect("/tmp/sock")?;

    let mut ancillary_buffer = [0; 128];
    let mut ancillary = SocketAncillary::new(&mut ancillary_buffer[..]);
    ancillary.add_fds(&[sock.as_raw_fd()][..]);

    let buf = [1; 8];
    let mut bufs = &mut [IoSlice::new(&buf[..])][..];
    sock.send_vectored_with_ancillary(bufs, &mut ancillary)?;
    Ok(())
}
```

## `add_creds`

```rust
pub fn add_creds(&mut self, creds: &[SocketCred]) -> bool
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Add credentials to the ancillary data.

The function returns `true` if there is enough space in the buffer.
If there is not enough space then no credentials will be appended.
Technically, that means this operation adds a control message with the level `SOL_SOCKET`
and type `SCM_CREDENTIALS`, `SCM_CREDS`, or `SCM_CREDS2`.

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L744).
