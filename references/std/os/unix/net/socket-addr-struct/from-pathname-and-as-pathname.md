# `std::os::unix::net::SocketAddr`: `from_pathname` and `as_pathname`

## `from_pathname`

```rust
pub fn from_pathname<P>(path: P) -> Result<SocketAddr>
where
    P: AsRef<Path>,
```

`impl SocketAddr`. Stable since 1.61.0.

Constructs a `SockAddr` with the family `AF_UNIX` and the provided path.

### Errors

Returns an error if the path is longer than `SUN_LEN` or if it contains
NULL bytes.

### Examples

```rust,ignore
use std::os::unix::net::SocketAddr;
use std::path::Path;

# fn main() -> std::io::Result<()> {
let address = SocketAddr::from_pathname("/path/to/socket")?;
assert_eq!(address.as_pathname(), Some(Path::new("/path/to/socket")));
# Ok(())
# }
```

Creating a `SocketAddr` with a NULL byte results in an error.

```rust,ignore
use std::os::unix::net::SocketAddr;

assert!(SocketAddr::from_pathname("/path/with/\0/bytes").is_err());
```

## `as_pathname`

```rust
#[must_use]
pub fn as_pathname(&self) -> Option<&Path>
```

`impl SocketAddr`. Stable since 1.10.0.

Returns the contents of this address if it is a `pathname` address.

### Examples

With a pathname:

```rust,ignore
use std::os::unix::net::UnixListener;
use std::path::Path;

fn main() -> std::io::Result<()> {
    let socket = UnixListener::bind("/tmp/sock")?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    assert_eq!(addr.as_pathname(), Some(Path::new("/tmp/sock")));
    Ok(())
}
```

Without a pathname:

```rust,ignore
use std::os::unix::net::UnixDatagram;

fn main() -> std::io::Result<()> {
    let socket = UnixDatagram::unbound()?;
    let addr = socket.local_addr().expect("Couldn't get local address");
    assert_eq!(addr.as_pathname(), None);
    Ok(())
}
```

Source: [`addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/addr.rs#L172).
