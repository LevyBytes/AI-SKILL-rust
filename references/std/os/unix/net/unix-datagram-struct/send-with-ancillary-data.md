# `std::os::unix::net::UnixDatagram`: `send_vectored_with_ancillary` and `send_vectored_with_ancillary_to`

## `send_vectored_with_ancillary_to`

```rust
pub fn send_vectored_with_ancillary_to<P: AsRef<Path>>(
    &self,
    bufs: &[IoSlice<'_>],
    ancillary: &mut SocketAncillary<'_>,
    path: P,
) -> Result<usize>
```

`impl UnixDatagram`. Nightly-only: `unix_socket_ancillary_data`.

Sends data and ancillary data on the socket to the specified address.

On success, returns the number of bytes written.

### Examples

```rust,ignore
#![feature(unix_socket_ancillary_data)]
use std::os::unix::net::{UnixDatagram, SocketAncillary};
use std::io::IoSlice;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    let buf1 = [1; 8];
    let buf2 = [2; 16];
    let buf3 = [3; 8];
    let bufs = &[
        IoSlice::new(&buf1),
        IoSlice::new(&buf2),
        IoSlice::new(&buf3),
    ][..];
    let fds = [0, 1, 2];
    let mut ancillary_buffer = [0; 128];
    let mut ancillary = SocketAncillary::new(&mut ancillary_buffer[..]);
    ancillary.add_fds(&fds[..]);
    sock.send_vectored_with_ancillary_to(bufs, &mut ancillary, "/some/sock")
        .expect("send_vectored_with_ancillary_to function failed");
    Ok(())
}
```

## `send_vectored_with_ancillary`

```rust
pub fn send_vectored_with_ancillary(
    &self,
    bufs: &[IoSlice<'_>],
    ancillary: &mut SocketAncillary<'_>,
) -> Result<usize>
```

`impl UnixDatagram`. Nightly-only: `unix_socket_ancillary_data`.

Sends data and ancillary data on the socket.

On success, returns the number of bytes written.

### Examples

```rust,ignore
#![feature(unix_socket_ancillary_data)]
use std::os::unix::net::{UnixDatagram, SocketAncillary};
use std::io::IoSlice;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    let buf1 = [1; 8];
    let buf2 = [2; 16];
    let buf3 = [3; 8];
    let bufs = &[
        IoSlice::new(&buf1),
        IoSlice::new(&buf2),
        IoSlice::new(&buf3),
    ][..];
    let fds = [0, 1, 2];
    let mut ancillary_buffer = [0; 128];
    let mut ancillary = SocketAncillary::new(&mut ancillary_buffer[..]);
    ancillary.add_fds(&fds[..]);
    sock.send_vectored_with_ancillary(bufs, &mut ancillary)
        .expect("send_vectored_with_ancillary function failed");
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L647).
