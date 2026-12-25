# `SocketAddr`: `From` a `SocketAddrV4`, `SocketAddrV6` or `(ip, port)` tuple

## `From<SocketAddrV4>` for `SocketAddr`

```rust
impl From<SocketAddrV4> for SocketAddr {
    fn from(sock4: SocketAddrV4) -> SocketAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Converts a [`SocketAddrV4`](../socket-addrv4-struct/socket-addrv4-struct.md) into a [`SocketAddr::V4`](socket-addr-enum.md).

## `From<SocketAddrV6>` for `SocketAddr`

```rust
impl From<SocketAddrV6> for SocketAddr {
    fn from(sock6: SocketAddrV6) -> SocketAddr;
}
```

Stable since 1.16.0; const is nightly-only: `const_convert`.

Converts a [`SocketAddrV6`](../socket-addrv6-struct/socket-addrv6-struct.md) into a [`SocketAddr::V6`](socket-addr-enum.md).

## `From<(I, u16)>` for `SocketAddr`

```rust
impl<I: Into<IpAddr>> From<(I, u16)> for SocketAddr {
    fn from(pieces: (I, u16)) -> SocketAddr;
}
```

Stable since 1.17.0; const is nightly-only: `const_convert`.

Converts a tuple struct (Into<[`IpAddr`](../ip-addr-enum/ip-addr-enum.md)>, `u16`) into a [`SocketAddr`](socket-addr-enum.md).

This conversion creates a [`SocketAddr::V4`](socket-addr-enum.md) for an [`IpAddr::V4`](../ip-addr-enum/ip-addr-enum.md)
and creates a [`SocketAddr::V6`](socket-addr-enum.md) for an [`IpAddr::V6`](../ip-addr-enum/ip-addr-enum.md).

`u16` is treated as port of the newly created [`SocketAddr`](socket-addr-enum.md).

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L644).
