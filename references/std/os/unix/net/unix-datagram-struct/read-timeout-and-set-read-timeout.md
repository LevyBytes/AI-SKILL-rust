# `std::os::unix::net::UnixDatagram`: `read_timeout` and `set_read_timeout`

## `set_read_timeout`

```rust
pub fn set_read_timeout(&self, timeout: Option<Duration>) -> Result<()>
```

`impl UnixDatagram`. Stable since 1.10.0.

Sets the read timeout for the socket.

If the provided value is [`None`](../../../../../core/option/option-enum/option-enum.md), then [`recv`](recv-and-recv-from.md#recv) and [`recv_from`](recv-and-recv-from.md#recv_from) calls will
block indefinitely. An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md)
is passed to this method.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_read_timeout(Some(Duration::new(1, 0)))
        .expect("set_read_timeout function failed");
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
    let result = socket.set_read_timeout(Some(Duration::new(0, 0)));
    let err = result.unwrap_err();
    assert_eq!(err.kind(), io::ErrorKind::InvalidInput);
    Ok(())
}
```

## `read_timeout`

```rust
pub fn read_timeout(&self) -> Result<Option<Duration>>
```

`impl UnixDatagram`. Stable since 1.10.0.

Returns the read timeout of this socket.

### Examples

```rust,ignore
use std::os::unix::net::UnixDatagram;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let sock = UnixDatagram::unbound()?;
    sock.set_read_timeout(Some(Duration::new(1, 0)))
        .expect("set_read_timeout function failed");
    assert_eq!(sock.read_timeout()?, Some(Duration::new(1, 0)));
    Ok(())
}
```

Source: [`datagram.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/datagram.rs#L745).
