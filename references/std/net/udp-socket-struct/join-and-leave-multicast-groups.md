# `UdpSocket`: `join_multicast_v4`, `join_multicast_v6`, `leave_multicast_v4` and `leave_multicast_v6`

## `join_multicast_v4`

```rust
pub fn join_multicast_v4(&self, multiaddr: &Ipv4Addr, interface: &Ipv4Addr) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Executes an operation of the `IP_ADD_MEMBERSHIP` type.

This function specifies a new multicast group for this socket to join.
The address must be a valid multicast address, and `interface` is the
address of the local interface with which the system should join the
multicast group. If it's equal to [`UNSPECIFIED`](../../../core/net/ipv4-addr-struct/unspecified-and-is-unspecified.md)
then an appropriate interface is chosen by the system.

## `join_multicast_v6`

```rust
pub fn join_multicast_v6(&self, multiaddr: &Ipv6Addr, interface: u32) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Executes an operation of the `IPV6_ADD_MEMBERSHIP` type.

This function specifies a new multicast group for this socket to join.
The address must be a valid multicast address, and `interface` is the
index of the interface to join/leave (or 0 to indicate any interface).

## `leave_multicast_v4`

```rust
pub fn leave_multicast_v4(&self, multiaddr: &Ipv4Addr, interface: &Ipv4Addr) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Executes an operation of the `IP_DROP_MEMBERSHIP` type.

For more information about this option, see [`UdpSocket::join_multicast_v4`](#join_multicast_v4).

## `leave_multicast_v6`

```rust
pub fn leave_multicast_v6(&self, multiaddr: &Ipv6Addr, interface: u32) -> Result<()>
```

`impl UdpSocket`. Stable since 1.9.0.

Executes an operation of the `IPV6_DROP_MEMBERSHIP` type.

For more information about this option, see [`UdpSocket::join_multicast_v6`](#join_multicast_v6).

Source: [`udp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/udp.rs#L600).
