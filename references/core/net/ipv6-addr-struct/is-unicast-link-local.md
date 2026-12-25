# `Ipv6Addr`: `is_unicast_link_local`

```rust
#[must_use]
pub const fn is_unicast_link_local(&self) -> bool
```

`impl Ipv6Addr`. Stable since 1.84.0; const since 1.84.0.

Returns `true` if the address is a unicast address with link-local scope,
as defined in [RFC 4291](https://tools.ietf.org/html/rfc4291).

A unicast address has link-local scope if it has the prefix `fe80::/10`, as per [RFC 4291 section 2.4](https://tools.ietf.org/html/rfc4291#section-2.4).
Note that this encompasses more addresses than those defined in [RFC 4291 section 2.5.6](https://tools.ietf.org/html/rfc4291#section-2.5.6),
which describes "Link-Local IPv6 Unicast Addresses" as having the following stricter format:

```text
| 10 bits  |         54 bits         |          64 bits           |
+----------+-------------------------+----------------------------+
|1111111010|           0             |       interface ID         |
+----------+-------------------------+----------------------------+
```

So while currently the only addresses with link-local scope an application will encounter are all in `fe80::/64`,
this might change in the future with the publication of new standards. More addresses in `fe80::/10` could be allocated,
and those addresses will have link-local scope.

Also note that while [RFC 4291 section 2.5.3](https://tools.ietf.org/html/rfc4291#section-2.5.3) mentions about the [loopback address](localhost-and-is-loopback.md#localhost) (`::1`) that "it is treated as having Link-Local scope",
this does not mean that the loopback address actually has link-local scope and this method will return `false` on it.

## Examples

```rust
use std::net::Ipv6Addr;

// The loopback address (`::1`) does not actually have link-local scope.
assert_eq!(Ipv6Addr::LOCALHOST.is_unicast_link_local(), false);

// Only addresses in `fe80::/10` have link-local scope.
assert_eq!(Ipv6Addr::new(0x2001, 0xdb8, 0, 0, 0, 0, 0, 0).is_unicast_link_local(), false);
assert_eq!(Ipv6Addr::new(0xfe80, 0, 0, 0, 0, 0, 0, 0).is_unicast_link_local(), true);

// Addresses outside the stricter `fe80::/64` also have link-local scope.
assert_eq!(Ipv6Addr::new(0xfe80, 0, 0, 1, 0, 0, 0, 0).is_unicast_link_local(), true);
assert_eq!(Ipv6Addr::new(0xfe81, 0, 0, 0, 0, 0, 0, 0).is_unicast_link_local(), true);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1814).
