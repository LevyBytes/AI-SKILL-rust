# `std::net::ToSocketAddrs` trait

`std::net::ToSocketAddrs`.

```rust
pub trait ToSocketAddrs
```

Stable since 1.0.0.

A trait for objects which can be converted or resolved to one or more
[`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) values.

This trait is used for generic address resolution when constructing network
objects. By default it is implemented for the following types:

 * [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md): [`to_socket_addrs`](to-socket-addrs-and-iter.md#to_socket_addrs) is the identity function.

 * [`SocketAddrV4`](../../../core/net/socket-addrv4-struct/socket-addrv4-struct.md), [`SocketAddrV6`](../../../core/net/socket-addrv6-struct/socket-addrv6-struct.md), [`(IpAddr, u16)`](../../../core/net/ip-addr-enum/ip-addr-enum.md),
   [`(Ipv4Addr, u16)`](../../../core/net/ipv4-addr-struct/ipv4-addr-struct.md), [`(Ipv6Addr, u16)`](../../../core/net/ipv6-addr-struct/ipv6-addr-struct.md):
   [`to_socket_addrs`](to-socket-addrs-and-iter.md#to_socket_addrs) constructs a [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) trivially.

 * [`(&str, u16)`](../../../core/primitive-types/str-type/str-type.md): [`&str`](../../../core/primitive-types/str-type/str-type.md) should be either a string representation
   of an [`IpAddr`](../../../core/net/ip-addr-enum/ip-addr-enum.md) address as expected by [`FromStr`](../../../core/str/from-str-trait.md) implementation or a host
   name. [`u16`](../../../core/primitive-types/integer-types/unsigned-types.md) is the port number.

 * [`&str`](../../../core/primitive-types/str-type/str-type.md): the string should be either a string representation of a
   [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) as expected by its [`FromStr`](../../../core/str/from-str-trait.md) implementation or a string like
   `<host_name>:<port>` pair where `<port>` is a [`u16`](../../../core/primitive-types/integer-types/unsigned-types.md) value.

 * [`&[SocketAddr]`](../../../core/net/socket-addr-enum/socket-addr-enum.md): all [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) values in the slice will be used.

This trait allows constructing network objects like [`TcpStream`](../tcp-stream-struct/tcp-stream-struct.md) or
[`UdpSocket`](../udp-socket-struct/udp-socket-struct.md) easily with values of various types for the bind/connection
address. It is needed because sometimes one type is more appropriate than
the other: for simple uses a string like `"localhost:12345"` is much nicer
than manual construction of the corresponding [`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md), but sometimes
[`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) value is *the* main source of the address, and converting it to
some other type (e.g., a string) just for it to be converted back to
[`SocketAddr`](../../../core/net/socket-addr-enum/socket-addr-enum.md) in constructor methods is pointless.

Addresses returned by the operating system that are not IP addresses are
silently ignored.

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/socket_addr.rs#L128).
