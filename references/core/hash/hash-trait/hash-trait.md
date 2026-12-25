# `std::hash::Hash` trait

`std::hash::Hash`, also `core::hash::Hash`.

```rust
pub trait Hash: PointeeSized
```

Stable since 1.0.0.

A hashable type.

Types implementing `Hash` are able to be [`hash`](hash-and-hash-slice.md#hash)ed with an instance of
[`Hasher`](../hasher-trait/hasher-trait.md).

## Implementing `Hash`

You can derive `Hash` with `#[derive(Hash)]` if all fields implement `Hash`.
The resulting hash will be the combination of the values from calling
[`hash`](hash-and-hash-slice.md#hash) on each field.

```rust
#[derive(Hash)]
struct Rustacean {
    name: String,
    country: String,
}
```

If you need more control over how a value is hashed, you can of course
implement the `Hash` trait yourself:

```rust
use std::hash::{Hash, Hasher};

struct Person {
    id: u32,
    name: String,
    phone: u64,
}

impl Hash for Person {
    fn hash<H: Hasher>(&self, state: &mut H) {
        self.id.hash(state);
        self.phone.hash(state);
    }
}
```

## `Hash` and `Eq`

When implementing both `Hash` and [`Eq`](../../cmp/eq-trait-and-derive.md), it is important that the following
property holds:

```text
k1 == k2 -> hash(k1) == hash(k2)
```

In other words, if two keys are equal, their hashes must also be equal.
[`HashMap`](../../../std/collections/hash-map/hash-map-struct/hash-map-struct.md) and [`HashSet`](../../../std/collections/hash-set/hash-set-struct/hash-set-struct.md) both rely on this behavior.

Thankfully, you won't need to worry about upholding this property when
deriving both [`Eq`](../../cmp/eq-trait-and-derive.md) and `Hash` with `#[derive(PartialEq, Eq, Hash)]`.

Violating this property is a logic error. The behavior resulting from a logic error is not
specified, but users of the trait must ensure that such logic errors do *not* result in
undefined behavior. This means that `unsafe` code **must not** rely on the correctness of these
methods.

## Prefix collisions

Implementations of `hash` should ensure that the data they
pass to the `Hasher` are prefix-free. That is,
values which are not equal should cause two different sequences of values to be written,
and neither of the two sequences should be a prefix of the other.

For example, the standard implementation of [`Hash` for `&str`](../../primitive-types/str-type/str-type.md) passes an extra
`0xFF` byte to the `Hasher` so that the values `("ab", "c")` and `("a", "bc")` hash differently.

## Portability

Due to differences in endianness and type sizes, data fed by `Hash` to a `Hasher`
should not be considered portable across platforms. Additionally the data passed by most
standard library types should not be considered stable between compiler versions.

This means tests shouldn't probe hard-coded hash values or data fed to a `Hasher` and
instead should check consistency with `Eq`.

Serialization formats intended to be portable between platforms or compiler versions should
either avoid encoding hashes or only rely on `Hash` and `Hasher` implementations that
provide additional guarantees.

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L185).
