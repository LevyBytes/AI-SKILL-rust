# `std::hash::SipHasher` struct

```rust
pub struct SipHasher(/* private fields */);
```

`std::hash::SipHasher`, also `core::hash::SipHasher`. Stable since 1.0.0. Deprecated since 1.13.0: use `std::hash::DefaultHasher` instead.

An implementation of SipHash 2-4.

See: <https://github.com/veorq/SipHash>

SipHash is a general-purpose hashing function: it runs at a good
speed (competitive with Spooky and City) and permits strong _keyed_
hashing. This lets you key your hash tables from a strong RNG, such as
[`rand::os::OsRng`](https://docs.rs/rand/latest/rand/rngs/struct.OsRng.html).

Although the SipHash algorithm is considered to be generally strong,
it is not intended for cryptographic purposes. As such, all
cryptographic uses of this implementation are _strongly discouraged_.

## `new`

```rust
#[must_use]
pub fn new() -> SipHasher
```

`impl SipHasher`. Stable since 1.0.0. Deprecated since 1.13.0: use `std::hash::DefaultHasher` instead.

Creates a new `SipHasher` with the two initial keys set to 0.

## `new_with_keys`

```rust
#[must_use]
pub fn new_with_keys(key0: u64, key1: u64) -> SipHasher
```

`impl SipHasher`. Stable since 1.0.0. Deprecated since 1.13.0: use `std::hash::DefaultHasher` instead.

Creates a `SipHasher` that is keyed off the provided keys.

## Trait implementations

```rust
impl Debug for SipHasher
impl Clone for SipHasher
impl Default for SipHasher
impl Hasher for SipHasher
```

Source: [`sip.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/sip.rs#L49).
