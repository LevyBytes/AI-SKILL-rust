# `From<SocketAddrV6>` for `SocketAddr`

```rust
impl From<SocketAddrV6> for SocketAddr {
    fn from(sock6: SocketAddrV6) -> SocketAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Converts a [`SocketAddrV6`](socket-addrv6-struct.md) into a [`SocketAddr::V6`](../socket-addr-enum/socket-addr-enum.md).

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L654).
