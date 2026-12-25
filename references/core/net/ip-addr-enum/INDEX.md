# `std::net::IpAddr` enum and its methods

- Open when one variable should hold an address of either IP version. [`std::net::IpAddr` enum](ip-addr-enum.md).
- Open when a socket must bind to an unspecified local address in the same IP version as a peer, or that address must be recognized. [`IpAddr`: `is_unspecified` and `unspecified_from`](is-unspecified-and-unspecified-from.md).
- Open when a peer of either IP version should be recognized as the local machine. [`IpAddr`: `is_loopback`](is-loopback.md).
- Open when a peer of either IP version should be public rather than from a private or reserved range. [`IpAddr`: `is_global`](is-global.md).
- Open when a group address of either IP version should be recognized. [`IpAddr`: `is_multicast`](is-multicast.md).
- Open when addresses from ranges set aside for examples or network tests should be recognized. [`IpAddr`: `is_documentation` and `is_benchmarking`](is-documentation-and-is-benchmarking.md).
- Open when code branches on the IP version without matching the variant. [`IpAddr`: `is_ipv4` and `is_ipv6`](is-ipv4-and-is-ipv6.md).
- Open when an address such as `::ffff:a.b.c.d` should compare equal to its IPv4 form. [`IpAddr`: `to_canonical`](to-canonical.md).
- Open when the four or sixteen bytes of an address are borrowed as a slice. [`IpAddr`: `as_octets`](as-octets.md).
- Open when an address of either version is read from bytes without converting them to `str` first. [`IpAddr`: `parse_ascii`](parse-ascii.md).
- Open when a version-specific address or four bytes must become the enum. [`IpAddr`: `From` an `Ipv4Addr`, `Ipv6Addr` or `[u8; 4]`](from-ipv4-ipv6-and-four-octets.md).
- Open when sixteen bytes or eight segments must become an IPv6 variant. [`IpAddr`: `From` a `[u8; 16]` or `[u16; 8]`](from-ipv6-octets-and-segments.md).
- Open when a bound or conversion depends on which traits `IpAddr` implements. [Traits implemented by `IpAddr`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
