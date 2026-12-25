# `std::os::windows::net::UnixStream`: `write_timeout` and `set_write_timeout`

## `set_write_timeout`

```rust
pub fn set_write_timeout(&self, dur: Option<Duration>) -> Result<()>
```

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Sets the write timeout for the socket.

If the provided value is [`None`](../../../../../core/option/option-enum/option-enum.md), then [`write`](../../../../../core/macros/write-macro.md) calls will block
indefinitely. An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is
passed to this method.

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_write_timeout(Some(Duration::new(1, 0)))
        .expect("Couldn't set write timeout");
    Ok(())
}
```

An [`Err`](../../../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../../../core/duration-struct/duration-struct.md) is passed to this
method:

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::io;
use std::os::windows::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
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

`impl UnixStream`. Nightly-only: `windows_unix_domain_sockets`.

Returns the write timeout of this socket.

### Examples

```rust,no_run
#![feature(windows_unix_domain_sockets)]
use std::os::windows::net::UnixStream;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let socket = UnixStream::connect("/tmp/sock")?;
    socket.set_write_timeout(Some(Duration::new(1, 0)))
        .expect("Couldn't set write timeout");
    assert_eq!(socket.write_timeout()?, Some(Duration::new(1, 0)));
    Ok(())
}
```

Source: [`stream.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/net/stream.rs#L279).
