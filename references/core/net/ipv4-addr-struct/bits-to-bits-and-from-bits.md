# `Ipv4Addr`: `BITS`, `to_bits` and `from_bits`

## `BITS`

```rust
pub const BITS: u32 = 32
```

`impl Ipv4Addr`. Stable since 1.80.0.

The size of an IPv4 address in bits.

### Examples

```rust
use std::net::Ipv4Addr;

assert_eq!(Ipv4Addr::BITS, 32);
```

## `to_bits`

```rust
#[must_use]
pub const fn to_bits(self) -> u32
```

`impl Ipv4Addr`. Stable since 1.80.0; const since 1.80.0.

Converts an IPv4 address into a `u32` representation using native byte order.

Although IPv4 addresses are big-endian, the `u32` value will use the target platform's
native byte order. That is, the `u32` value is an integer representation of the IPv4
address and not an integer interpretation of the IPv4 address's big-endian bitstring. This
means that the `u32` value masked with `0xffffff00` will set the last octet in the address
to 0, regardless of the target platform's endianness.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::new(0x12, 0x34, 0x56, 0x78);
assert_eq!(0x12345678, addr.to_bits());
```

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::new(0x12, 0x34, 0x56, 0x78);
let addr_bits = addr.to_bits() & 0xffffff00;
assert_eq!(Ipv4Addr::new(0x12, 0x34, 0x56, 0x00), Ipv4Addr::from_bits(addr_bits));

```

## `from_bits`

```rust
#[must_use]
pub const fn from_bits(bits: u32) -> Ipv4Addr
```

`impl Ipv4Addr`. Stable since 1.80.0; const since 1.80.0.

Converts a native byte order `u32` into an IPv4 address.

See [`Ipv4Addr::to_bits`](#to_bits) for an explanation on endianness.

### Examples

```rust
use std::net::Ipv4Addr;

let addr = Ipv4Addr::from_bits(0x12345678);
assert_eq!(Ipv4Addr::new(0x12, 0x34, 0x56, 0x78), addr);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L586).
