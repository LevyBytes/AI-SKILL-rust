# Unstable library features: TCP, IP addresses and Unix sockets

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `acceptfilter` | no public item | [#121891](https://github.com/rust-lang/rust/issues/121891) |
| `addr_parse_ascii` | `SocketAddrV6::parse_ascii`, `SocketAddrV4::parse_ascii`, `Ipv4Addr::parse_ascii` and 3 more | [#101035](https://github.com/rust-lang/rust/issues/101035) |
| `addr_unspecified_from` | `SocketAddr::unspecified_from`, `IpAddr::unspecified_from` | [#158975](https://github.com/rust-lang/rust/issues/158975) |
| `gethostname` | `net::hostname::hostname` | [#135142](https://github.com/rust-lang/rust/issues/135142) |
| `ip` | `Ipv6MulticastScope::fmt`, `net::ip_addr::Ipv4Addr::is_benchmarking`, `Ipv6Addr::is_unicast_global` and 18 more | [#27709](https://github.com/rust-lang/rust/issues/27709) |
| `ip_as_octets` | `Ipv4Addr::as_octets`, `IpAddr::as_octets`, `Ipv6Addr::as_octets` | [#137259](https://github.com/rust-lang/rust/issues/137259) |
| `ip_multicast_reserved` | no public item | none |
| `peer_credentials_unix_socket` | no public item | [#42839](https://github.com/rust-lang/rust/issues/42839) |
| `tcp_deferaccept` | no public item | [#119639](https://github.com/rust-lang/rust/issues/119639) |
| `tcp_keepalive` | `net::tcp::TcpStream::set_keepalive`, `TcpStream::keepalive` | [#155889](https://github.com/rust-lang/rust/issues/155889) |
| `tcp_linger` | `net::tcp::TcpStream::set_linger`, `TcpStream::linger` | [#88494](https://github.com/rust-lang/rust/issues/88494) |
| `tcplistener_into_incoming` | `IntoIncoming::fmt`, `IntoIncoming::next`, `net::tcp::TcpListener::into_incoming` and 2 more | [#88373](https://github.com/rust-lang/rust/issues/88373) |
| `unix_set_mark` | `UnixStream::set_mark`, `UnixDatagram::set_mark` | [#96467](https://github.com/rust-lang/rust/issues/96467) |
| `unix_socket_ancillary_data` | `os::unix::net::ancillary::SocketCred`, `UnixStream::send_vectored_with_ancillary`, `Messages::next` and 35 more | [#76915](https://github.com/rust-lang/rust/issues/76915) |
| `unix_socket_exclbind` | no public item | [#123481](https://github.com/rust-lang/rust/issues/123481) |
| `unix_socket_peek` | `UnixDatagram::peek_from`, `UnixStream::peek`, `UnixDatagram::peek` | [#76923](https://github.com/rust-lang/rust/issues/76923) |
| `windows_net` | `windows`, `sys::net::connection::socket::windows::Socket` | none |
| `windows_unix_domain_sockets` | `SocketAddr::fmt`, `os::windows::net`, `UnixListener::from_raw_socket` and 52 more | [#150487](https://github.com/rust-lang/rust/issues/150487) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
