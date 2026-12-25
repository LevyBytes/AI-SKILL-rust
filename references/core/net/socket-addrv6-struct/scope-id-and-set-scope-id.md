# `SocketAddrV6`: `scope_id` and `set_scope_id`

## `scope_id`

```rust
#[must_use]
pub const fn scope_id(&self) -> u32
```

`impl SocketAddrV6`. Stable since 1.0.0; const since 1.69.0.

Returns the scope ID associated with this address.

This information corresponds to the `sin6_scope_id` field in C's `netinet/in.h`,
as specified in [IETF RFC 2553, Section 3.3](https://tools.ietf.org/html/rfc2553#section-3.3).

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 78);
assert_eq!(socket.scope_id(), 78);
```

## `set_scope_id`

```rust
pub const fn set_scope_id(&mut self, new_scope_id: u32)
```

`impl SocketAddrV6`. Stable since 1.9.0; const since 1.87.0.

Changes the scope ID associated with this socket address.

See [`SocketAddrV6::scope_id`](#scope_id)'s documentation for more details.

### Examples

```rust
use std::net::{SocketAddrV6, Ipv6Addr};

let mut socket = SocketAddrV6::new(Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1), 8080, 0, 78);
socket.set_scope_id(42);
assert_eq!(socket.scope_id(), 42);
```

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L617).
