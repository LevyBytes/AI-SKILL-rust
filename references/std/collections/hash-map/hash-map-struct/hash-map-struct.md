# `HashMap` struct and the `hash_map` module

```rust
pub struct HashMap<K, V, S = RandomState, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::HashMap`, also `std::collections::HashMap`.

Stable since 1.0.0.

A [hash map](../../choosing-a-collection.md#use-a-hashmap-when) implemented with quadratic probing and SIMD lookup.

By default, `HashMap` uses a hashing algorithm selected to provide
resistance against HashDoS attacks. The algorithm is randomly seeded, and a
reasonable best-effort is made to generate this seed from a high quality,
secure source of randomness provided by the host without blocking the
program. Because of this, the randomness of the seed depends on the output
quality of the system's random number generator when the seed is created.
In particular, seeds generated when the system's entropy pool is abnormally
low such as during system boot may be of a lower quality.

The default hashing algorithm is currently SipHash 1-3, though this is
subject to change at any point in the future. While its performance is very
competitive for medium sized keys, other hashing algorithms will outperform
it for small keys such as integers as well as large keys such as long
strings, though those algorithms will typically *not* protect against
attacks such as HashDoS.

The hashing algorithm can be replaced on a per-`HashMap` basis using the
[`default`](../../../../core/default-trait/implementing-default.md), [`with_hasher`](with-hasher-with-capacity-and-hasher-and-hasher.md#with_hasher), and [`with_capacity_and_hasher`](with-hasher-with-capacity-and-hasher-and-hasher.md#with_capacity_and_hasher) methods.
There are many alternative [hashing algorithms available on crates.io](https://crates.io/keywords/hasher).

It is required that the keys implement the [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) and [`Hash`](../../../../core/hash/hash-trait/hash-trait.md) traits, although
this can frequently be achieved by using `#[derive(PartialEq, Eq, Hash)]`.
If you implement these yourself, it is important that the following
property holds:

```text
k1 == k2 -> hash(k1) == hash(k2)
```

In other words, if two keys are equal, their hashes must be equal.
Violating this property is a logic error.

It is also a logic error for a key to be modified in such a way that the key's
hash, as determined by the [`Hash`](../../../../core/hash/hash-trait/hash-trait.md) trait, or its equality, as determined by
the [`Eq`](../../../../core/cmp/eq-trait-and-derive.md) trait, changes while it is in the map. This is normally only
possible through [`Cell`](../../../../core/cell/cell-struct/cell-struct.md), [`RefCell`](../../../../core/cell/ref-cell-struct/ref-cell-struct.md), global state, I/O, or unsafe code.

The behavior resulting from either logic error is not specified, but will
be encapsulated to the `HashMap` that observed the logic error and not
result in undefined behavior. This could include panics, incorrect results,
aborts, memory leaks, and non-termination.

The hash table implementation is a Rust port of Google's [SwissTable](https://abseil.io/blog/20180927-swisstables).
The original C++ version of SwissTable can be found [here](https://github.com/abseil/abseil-cpp/blob/master/absl/container/internal/raw_hash_set.h), and this
[CppCon talk](https://www.youtube.com/watch?v=ncHmEUmJZf4) gives an overview of how the algorithm works.

## `std::collections::hash_map` module

Module `std::collections::hash_map`. Stable since 1.0.0.

A [hash map](../../choosing-a-collection.md#use-a-hashmap-when) implemented with quadratic probing and SIMD lookup.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L245), [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
