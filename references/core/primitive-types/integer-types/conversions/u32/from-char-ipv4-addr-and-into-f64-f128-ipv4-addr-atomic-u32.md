# `u32`: lossless `From` conversions from `char` and `Ipv4Addr` and into `f64`, `f128`, `Ipv4Addr` and `AtomicU32`

## `From<u32>` for `f64`

```rust
impl From<u32> for f64 {
    fn from(small: u32) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u32`](../../unsigned-types.md) to [`f64`](../../../float-types/f64-type.md) losslessly.

## `From<u32>` for `f128`

```rust
impl From<u32> for f128 {
    fn from(small: u32) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`u32`](../../unsigned-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<char>` for `u32`

```rust
impl From<char> for u32 {
    fn from(c: char) -> Self;
}
```

Stable since 1.13.0; const is nightly-only: `const_convert`.

Converts a [`char`](../../../char-type/char-type.md) into a [`u32`](../../unsigned-types.md).

### Examples

```rust
let c = 'c';
let u = u32::from(c);

assert!(4 == size_of_val(&u))
```

## `From<Ipv4Addr>` for `u32`

```rust
impl From<Ipv4Addr> for u32 {
    fn from(ip: Ipv4Addr) -> u32;
}
```

Stable since 1.1.0; const is nightly-only: `const_convert`.

Uses [`Ipv4Addr::to_bits`](../../../../net/ipv4-addr-struct/bits-to-bits-and-from-bits.md#to_bits) to convert an IPv4 address to a host byte order `u32`.

## `From<u32>` for `Ipv4Addr`

```rust
impl From<u32> for Ipv4Addr {
    fn from(ip: u32) -> Ipv4Addr;
}
```

Stable since 1.1.0; const is nightly-only: `const_convert`.

Uses [`Ipv4Addr::from_bits`](../../../../net/ipv4-addr-struct/bits-to-bits-and-from-bits.md#from_bits) to convert a host byte order `u32` into an IPv4 address.

## `From<u32>` for `AtomicU32`

```rust
impl From<u32> for AtomicU32 {
    fn from(v: u32) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `u32` into an `AtomicU32`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L242), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs), [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs) and 1 more files.
