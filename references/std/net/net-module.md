# `std::net` module

Module `std::net`. Stable since 1.0.0.

Networking primitives for TCP/UDP communication.

This module provides networking functionality for the Transmission Control and User
Datagram Protocols, as well as types for IP and socket addresses and functions related
to network properties.

## Organization

* [`TcpListener`](tcp-listener-struct/tcp-listener-struct.md) and [`TcpStream`](tcp-stream-struct/tcp-stream-struct.md) provide functionality for communication over TCP
* [`UdpSocket`](udp-socket-struct/udp-socket-struct.md) provides functionality for communication over UDP
* [`IpAddr`](../../core/net/ip-addr-enum/ip-addr-enum.md) represents IP addresses of either IPv4 or IPv6; [`Ipv4Addr`](../../core/net/ipv4-addr-struct/ipv4-addr-struct.md) and
  [`Ipv6Addr`](../../core/net/ipv6-addr-struct/ipv6-addr-struct.md) are respectively IPv4 and IPv6 addresses
* [`SocketAddr`](../../core/net/socket-addr-enum/socket-addr-enum.md) represents socket addresses of either IPv4 or IPv6; [`SocketAddrV4`](../../core/net/socket-addrv4-struct/socket-addrv4-struct.md)
  and [`SocketAddrV6`](../../core/net/socket-addrv6-struct/socket-addrv6-struct.md) are respectively IPv4 and IPv6 socket addresses
* [`ToSocketAddrs`](to-socket-addrs-trait/to-socket-addrs-trait.md) is a trait that is used for generic address resolution when interacting
  with networking objects like [`TcpListener`](tcp-listener-struct/tcp-listener-struct.md), [`TcpStream`](tcp-stream-struct/tcp-stream-struct.md) or [`UdpSocket`](udp-socket-struct/udp-socket-struct.md)
* Other types are return or parameter types for various methods in this module

Rust disables inheritance of socket objects to child processes by default when possible.  For
example, through the use of the `CLOEXEC` flag in UNIX systems or the `HANDLE_FLAG_INHERIT`
flag on Windows.

Source: [`net`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/mod.rs).
