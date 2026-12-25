# `std::os::linux::net::UnixSocketExt`: `passcred` and `set_passcred`

```rust
pub trait UnixSocketExt
```

`std::os::linux::net::UnixSocketExt`. Nightly-only: `unix_socket_ancillary_data`.

Linux-specific functionality for `AF_UNIX` sockets [`UnixDatagram`](../../unix/net/unix-datagram-struct/unix-datagram-struct.md)
and [`UnixStream`](../../unix/net/unix-stream-struct/unix-stream-struct.md).

## `passcred`

```rust
fn passcred(&self) -> Result<bool>
```

Required. Nightly-only: `unix_socket_ancillary_data`.

Query the current setting of socket option `SO_PASSCRED`.

## `set_passcred`

```rust
fn set_passcred(&self, passcred: bool) -> Result<()>
```

Required. Nightly-only: `unix_socket_ancillary_data`.

Enable or disable socket option `SO_PASSCRED`.

This option enables the credentials of the sending process to be
received as a control message in [`AncillaryData`](../../unix/net/control-message-types.md).

### Examples

```rust,ignore
#![feature(unix_socket_ancillary_data)]
#[cfg(target_os = "linux")]
use std::os::linux::net::UnixSocketExt;
#[cfg(target_os = "android")]
use std::os::android::net::UnixSocketExt;
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_passcred(true).expect("set_passcred failed");
    Ok(())
}
```

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/net/linux_ext/socket.rs#L13).
