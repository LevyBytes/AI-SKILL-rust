# `TcpStream`: `write_timeout` and `set_write_timeout`

## `set_write_timeout`

```rust
pub fn set_write_timeout(&self, dur: Option<Duration>) -> Result<()>
```

`impl TcpStream`. Stable since 1.4.0.

Sets the write timeout to the timeout specified.

If the value specified is [`None`](../../../core/option/option-enum/option-enum.md), then [`write`](../../../core/io/write-trait/write.md) calls will block
indefinitely. An [`Err`](../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../core/duration-struct/duration-struct.md) is
passed to this method.

### Platform-specific behavior

Platforms may return a different error code whenever a write times out
as a result of setting this option. For example Unix typically returns
an error of the kind [`WouldBlock`](../../../core/io/error-kind-enum/error-kind-enum.md), but Windows may return [`TimedOut`](../../../core/io/error-kind-enum/error-kind-enum.md).

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_write_timeout(None).expect("set_write_timeout should succeed");
```

An [`Err`](../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../core/duration-struct/duration-struct.md) is passed to this
method:

```rust,no_run
use std::io;
use std::net::TcpStream;
use std::time::Duration;

let stream = TcpStream::connect("127.0.0.1:8080").unwrap();
let result = stream.set_write_timeout(Some(Duration::new(0, 0)));
let err = result.unwrap_err();
assert_eq!(err.kind(), io::ErrorKind::InvalidInput)
```

## `write_timeout`

```rust
pub fn write_timeout(&self) -> Result<Option<Duration>>
```

`impl TcpStream`. Stable since 1.4.0.

Returns the write timeout of this socket.

If the timeout is [`None`](../../../core/option/option-enum/option-enum.md), then [`write`](../../../core/io/write-trait/write.md) calls will block indefinitely.

### Platform-specific behavior

Some platforms do not provide access to the current timeout.

### Examples

```rust,no_run
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:8080")
                       .expect("Couldn't connect to the server...");
stream.set_write_timeout(None).expect("set_write_timeout should succeed");
assert_eq!(stream.write_timeout().unwrap(), None);
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L355).
