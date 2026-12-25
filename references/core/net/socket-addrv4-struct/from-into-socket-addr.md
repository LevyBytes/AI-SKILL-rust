# `From<SocketAddrV4>` for `SocketAddr`

```rust
impl From<SocketAddrV4> for SocketAddr {
    fn from(sock4: SocketAddrV4) -> SocketAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Converts a [`SocketAddrV4`](socket-addrv4-struct.md) into a [`SocketAddr::V4`](../socket-addr-enum/socket-addr-enum.md).

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L644).
