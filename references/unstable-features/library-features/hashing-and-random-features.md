# Unstable library features: hashing and random values

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `hasher_prefixfree_extras` | `Hasher::write_str`, `hash::Hasher::write_length_prefix` | [#96762](https://github.com/rust-lang/rust/issues/96762) |
| `hashmap_internals` | no public item | none |
| `random` | `RangeInclusive::sample`, `RangeFull::sample`, `Distribution::sample` and 13 more | [#130703](https://github.com/rust-lang/rust/issues/130703) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
