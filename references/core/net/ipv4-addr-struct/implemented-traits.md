# Traits implemented by `Ipv4Addr`

## Operator traits

```rust
impl Not for Ipv4Addr
impl Not for &Ipv4Addr
impl BitAndAssign for Ipv4Addr
impl BitAndAssign<&Ipv4Addr> for Ipv4Addr
impl BitAnd for Ipv4Addr
impl BitAnd<&Ipv4Addr> for Ipv4Addr
impl BitAnd<Ipv4Addr> for &Ipv4Addr
impl BitAnd<&Ipv4Addr> for &Ipv4Addr
impl BitOrAssign for Ipv4Addr
impl BitOrAssign<&Ipv4Addr> for Ipv4Addr
impl BitOr for Ipv4Addr
impl BitOr<&Ipv4Addr> for Ipv4Addr
impl BitOr<Ipv4Addr> for &Ipv4Addr
impl BitOr<&Ipv4Addr> for &Ipv4Addr
```

## Conversion traits

```rust
impl From<Ipv4Addr> for IpAddr
impl From<Ipv4Addr> for u32
impl From<u32> for Ipv4Addr
impl From<[u8; 4]> for Ipv4Addr
impl FromStr for Ipv4Addr
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for Ipv4Addr
impl StructuralPartialEq for Ipv4Addr
impl PartialEq for Ipv4Addr
impl Eq for Ipv4Addr
impl Copy for Ipv4Addr
impl Hash for Ipv4Addr
impl PartialEq<Ipv4Addr> for IpAddr
impl PartialEq<IpAddr> for Ipv4Addr
impl PartialOrd for Ipv4Addr
impl PartialOrd<Ipv4Addr> for IpAddr
impl PartialOrd<IpAddr> for Ipv4Addr
impl Ord for Ipv4Addr
```

## Formatting and error traits

```rust
impl Display for Ipv4Addr
impl Debug for Ipv4Addr
```

## Iterator traits

```rust
impl TrustedStep for Ipv4Addr
impl Step for Ipv4Addr
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L74).
