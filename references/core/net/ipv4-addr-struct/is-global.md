# `Ipv4Addr`: `is_global`

```rust
#[must_use]
pub const fn is_global(&self) -> bool
```

`impl Ipv4Addr`. Nightly-only: `ip`.

Returns [`true`](../../primitive-types/bool-type/bool-type.md) if the address appears to be globally reachable
as specified by the [IANA IPv4 Special-Purpose Address Registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml).

Whether or not an address is practically reachable will depend on your
network configuration. Most IPv4 addresses are globally reachable, unless
they are specifically defined as *not* globally reachable.

Non-exhaustive list of notable addresses that are not globally reachable:

- The [unspecified address](unspecified-and-is-unspecified.md#unspecified) ([`is_unspecified`](unspecified-and-is-unspecified.md#is_unspecified))
- Addresses reserved for private use ([`is_private`](is-private.md))
- Addresses in the shared address space ([`is_shared`](is-shared.md))
- Loopback addresses ([`is_loopback`](localhost-and-is-loopback.md#is_loopback))
- Link-local addresses ([`is_link_local`](is-link-local.md))
- Addresses reserved for documentation ([`is_documentation`](is-documentation.md))
- Addresses reserved for benchmarking ([`is_benchmarking`](is-benchmarking.md))
- Reserved addresses ([`is_reserved`](is-reserved.md))
- The [broadcast address](broadcast-and-is-broadcast.md#broadcast) ([`is_broadcast`](broadcast-and-is-broadcast.md#is_broadcast))

For the complete overview of which addresses are globally reachable, see the table at the [IANA IPv4 Special-Purpose Address Registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml).

## Examples

The full example is in [is-global-example.rs](../../../../assets/core/is-global-example.rs), 42 lines.

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L916).
