# `UdpSocket`: `write_timeout` and `set_write_timeout`

## `set_write_timeout`

```rust
pub fn set_write_timeout(&self, dur: Option<Duration>) -> Result<()>
```

`impl UdpSocket`. Stable since 1.4.0.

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
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_write_timeout(None).expect("set_write_timeout should succeed");
```

An [`Err`](../../../core/result/result-enum/result-enum.md) is returned if the zero [`Duration`](../../../core/duration-struct/duration-struct.md) is passed to this
method:

```rust,no_run
use std::io;
use std::net::UdpSocket;
use std::time::Duration;

let socket = UdpSocket::bind("127.0.0.1:34254").unwrap();
let result = socket.set_write_timeout(Some(Duration::new(0, 0)));
let err = result.unwrap_err();
assert_eq!(err.kind(), io::ErrorKind::InvalidInput)
```

## `write_timeout`

```rust
pub fn write_timeout(&self) -> Result<Option<Duration>>
```

`impl UdpSocket`. Stable since 1.4.0.

Returns the write timeout of this socket.

If the timeout is [`None`](../../../core/option/option-enum/option-enum.md), then [`write`](../../../core/io/write-trait/write.md) calls will block indefinitely.

### Examples

```rust,no_run
use std::net::UdpSocket;

let socket = UdpSocket::bind("127.0.0.1:34254").expect("bind should succeed");
socket.set_write_timeout(None).expect("set_write_timeout should succeed");
assert_eq!(socket.write_timeout().unwrap(), None);
```

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L362).
