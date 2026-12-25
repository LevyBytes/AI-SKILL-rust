# `std::os::unix::net::UnixStream`: `read_timeout` and `set_read_timeout`

## `set_read_timeout`

```rust
pub fn set_read_timeout(&self, timeout: Option<Duration>) -> Result<()>
```

`impl UnixStream`. Stable since 1.10.0.

Sets the read timeout for the socket.

If the provided value is [`None`](../../../../../core/option/option-enum/option-enum.md), then [`read`](../../../../../alloc/io/read-trait/read.md) calls will block
indefinitely. An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is passed to this
method.

### Examples

```rust,ignore
use std::os::unix::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_read_timeout(Some(Duration::new(1, 0))).expect("Couldn't set read timeout");
    Ok(())
}
```

An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is passed to this
method:

```rust,ignore
use std::io;
use std::os::unix::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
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

`impl UnixStream`. Stable since 1.10.0.

Returns the read timeout of this socket.

### Examples

```rust,ignore
use std::os::unix::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_read_timeout(Some(Duration::new(1, 0))).expect("Couldn't set read timeout");
    assert_eq!(socket.read_timeout()?, Some(Duration::new(1, 0)));
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/stream.rs#L321).
