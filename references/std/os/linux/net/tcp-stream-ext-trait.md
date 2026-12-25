# `std::os::linux::net::TcpStreamExt`: `quickack` and `set_quickack`

```rust
pub trait TcpStreamExt
```

`std::os::linux::net::TcpStreamExt`. Stable since 1.89.0.

Os-specific extensions for [`TcpStream`](../../../net/tcp-stream-struct/tcp-stream-struct.md)

## `set_quickack`

```rust
fn set_quickack(&self, quickack: bool) -> Result<()>
```

Required. Stable since 1.89.0.

Enable or disable `TCP_QUICKACK`.

This flag causes Linux to eagerly send ACKs rather than delaying them.
Linux may reset this flag after further operations on the socket.

See [`man 7 tcp`](https://man7.org/linux/man-pages/man7/tcp.7.html) and
[TCP delayed acknowledgement](https://en.wikipedia.org/wiki/TCP_delayed_acknowledgment)
for more information.

### Examples

```rust,ignore
use std::net::TcpStream;
#[cfg(target_os = "linux")]
use std::os::linux::net::TcpStreamExt;
#[cfg(target_os = "android")]
use std::os::android::net::TcpStreamExt;

let stream = TcpStream::connect("127.0.0.1:8080")
        .expect("Couldn't connect to the server...");
stream.set_quickack(true).expect("set_quickack call failed");
```

## `quickack`

```rust
fn quickack(&self) -> Result<bool>
```

Required. Stable since 1.89.0.

Gets the value of the `TCP_QUICKACK` option on this socket.

For more information about this option, see [`TcpStreamExt::set_quickack`](#set_quickack).

### Examples

```rust,ignore
use std::net::TcpStream;
#[cfg(target_os = "linux")]
use std::os::linux::net::TcpStreamExt;
#[cfg(target_os = "android")]
use std::os::android::net::TcpStreamExt;

let stream = TcpStream::connect("127.0.0.1:8080")
        .expect("Couldn't connect to the server...");
stream.set_quickack(true).expect("set_quickack call failed");
assert_eq!(stream.quickack().unwrap_or(false), true);
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/net/linux_ext/tcp.rs#L14).
