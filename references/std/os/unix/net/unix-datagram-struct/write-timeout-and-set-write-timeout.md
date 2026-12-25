# `std::os::unix::net::UnixDatagram`: `write_timeout` and `set_write_timeout`

## `set_write_timeout`

```rust
pub fn set_write_timeout(&self, timeout: Option<Duration>) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.10.0.

Sets the write timeout for the socket.

If the provided value is [`None`](../../../../../core/option/option-enum/option-enum.md), then [`send`](send-send-to-and-send-to-addr.md#send) and [`send_to`](send-send-to-and-send-to-addr.md#send_to) calls will
block indefinitely. An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is passed to this
method.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_write_timeout(Some(Duration::new(1, 0)))
        .expect("set_write_timeout function failed");
    Ok(())
}
```

An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is passed to this
method:

```rust,ignore
use std::io;
use std::os::unix::net::UnixDatagram;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::unbound()?;
    let result = socket.set_write_timeout(Some(Duration::new(0, 0)));
    let err = result.unwrap_err();
    assert_eq!(err.kind(), io::ErrorKind::InvalidInput);
    Ok(())
}
```

## `write_timeout`

```rust
pub fn write_timeout(&self) -> Result<Option<Duration>>
```

`impl UnixDatagram`. Stable since 1.10.0.

Returns the write timeout of this socket.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_write_timeout(Some(Duration::new(1, 0)))
        .expect("set_write_timeout function failed");
    assert_eq!(sock.write_timeout()?, Some(Duration::new(1, 0)));
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L791).
