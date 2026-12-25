# `Ipv6Addr`: `BITS`, `to_bits` and `from_bits`

## `BITS`

```rust
pub const BITS: u32 = 128
```

`impl Ipv6Addr`. Stable since 1.80.0.

The size of an IPv6 address in bits.

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::BITS, 128);
```

## `to_bits`

```rust
#[must_use]
pub const fn to_bits(self) -> u128
```

`impl Ipv6Addr`. Stable since 1.80.0; const since 1.80.0.

Converts an IPv6 address into a `u128` representation using native byte order.

Although IPv6 addresses are big-endian, the `u128` value will use the target platform's
native byte order. That is, the `u128` value is an integer representation of the IPv6
address and not an integer interpretation of the IPv6 address's big-endian bitstring. This
means that the `u128` value masked with `0xffffffffffffffffffffffffffff0000_u128` will set
the last segment in the address to 0, regardless of the target platform's endianness.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::new(
    0x1020, 0x3040, 0x5060, 0x7080,
    0x90A0, 0xB0C0, 0xD0E0, 0xF00D,
);
assert_eq!(0x102030405060708090A0B0C0D0E0F00D_u128, addr.to_bits());
```

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::new(
    0x1020, 0x3040, 0x5060, 0x7080,
    0x90A0, 0xB0C0, 0xD0E0, 0xF00D,
);
let addr_bits = addr.to_bits() & 0xffffffffffffffffffffffffffff0000_u128;
assert_eq!(
    Ipv6Addr::new(
        0x1020, 0x3040, 0x5060, 0x7080,
        0x90A0, 0xB0C0, 0xD0E0, 0x0000,
    ),
    Ipv6Addr::from_bits(addr_bits));

```

## `from_bits`

```rust
#[must_use]
pub const fn from_bits(bits: u128) -> Ipv6Addr
```

`impl Ipv6Addr`. Stable since 1.80.0; const since 1.80.0.

Converts a native byte order `u128` into an IPv6 address.

See [`Ipv6Addr::to_bits`](#to_bits) for an explanation on endianness.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::from_bits(0x102030405060708090A0B0C0D0E0F00D_u128);
assert_eq!(
    Ipv6Addr::new(
        0x1020, 0x3040, 0x5060, 0x7080,
        0x90A0, 0xB0C0, 0xD0E0, 0xF00D,
    ),
    addr);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1405).
