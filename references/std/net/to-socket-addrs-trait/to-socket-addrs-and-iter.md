# `ToSocketAddrs`: `to_socket_addrs` and `Iter`

## `Iter`

```rust
type Iter: Iterator<Item = SocketAddr>
```

Required. Stable since 1.0.0.

Returned iterator over socket addresses which this type may correspond
to.

## `to_socket_addrs`

```rust
fn to_socket_addrs(&self) -> Result<Self::Iter>
```

Required. Stable since 1.0.0.

Converts this object to an iterator of resolved [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md)s.

The returned iterator might not actually yield any values depending on the
outcome of any resolution performed.

Note that this function may block the current thread while resolution is
performed.

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/socket_addr.rs#L132).
