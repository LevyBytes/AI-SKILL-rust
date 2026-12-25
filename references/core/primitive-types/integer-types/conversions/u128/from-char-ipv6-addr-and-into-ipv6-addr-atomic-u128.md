# `u128`: lossless `From` conversions from `char` and `Ipv6Addr` and into `Ipv6Addr` and `AtomicU128`

## `From<char>` for `u128`

```rust
impl From<char> for u128 {
    fn from(c: char) -> Self;
}
```

Stable since 1.51.0; const is nightly-only: `const_convert`.

Converts a [`char`](../../../char-type/char-type.md) into a [`u128`](../../unsigned-types.md).

### Examples

```rust
let c = '⚙';
let u = u128::from(c);

assert!(16 == size_of_val(&u))
```

## `From<Ipv6Addr>` for `u128`

```rust
impl From<Ipv6Addr> for u128 {
    fn from(ip: Ipv6Addr) -> u128;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Uses [`Ipv6Addr::to_bits`](../../../../net/ipv6-addr-struct/bits-to-bits-and-from-bits.md#to_bits) to convert an IPv6 address to a host byte order `u128`.

## `From<u128>` for `Ipv6Addr`

```rust
impl From<u128> for Ipv6Addr {
    fn from(ip: u128) -> Ipv6Addr;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Uses [`Ipv6Addr::from_bits`](../../../../net/ipv6-addr-struct/bits-to-bits-and-from-bits.md#from_bits) to convert a host byte order `u128` to an IPv6 address.

## `From<u128>` for `AtomicU128`

```rust
impl From<u128> for AtomicU128 {
    fn from(v: u128) -> Self;
}
```

Nightly-only: `integer_atomics`; const is nightly-only: `const_convert`.

Converts an `u128` into an `AtomicU128`.

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L80), [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
