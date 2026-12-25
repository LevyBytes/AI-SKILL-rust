# `std::hash::Hasher` trait

`std::hash::Hasher`, also `core::hash::Hasher`.

```rust
pub trait Hasher
```

Stable since 1.0.0.

A trait for hashing an arbitrary stream of bytes.

Instances of `Hasher` usually represent state that is changed while hashing
data.

`Hasher` provides a fairly basic interface for retrieving the generated hash
(with [`finish`](finish.md)), and writing integers as well as slices of bytes into an
instance (with [`write`](write.md) and [`write_u8`](writing-unsigned-integers.md#write_u8) etc.). Most of the time, `Hasher`
instances are used in conjunction with the [`Hash`](../hash-trait/hash-trait.md) trait.

This trait provides no guarantees about how the various `write_*` methods are
defined and implementations of [`Hash`](../hash-trait/hash-trait.md) should not assume that they work one
way or another. You cannot assume, for example, that a [`write_u32`](writing-unsigned-integers.md#write_u32) call is
equivalent to four calls of [`write_u8`](writing-unsigned-integers.md#write_u8).  Nor can you assume that adjacent
`write` calls are merged, so it's possible, for example, that

```rust
# fn foo(hasher: &mut impl std::hash::Hasher) {
hasher.write(&[1, 2]);
hasher.write(&[3, 4, 5, 6]);
# }
```

and

```rust
# fn foo(hasher: &mut impl std::hash::Hasher) {
hasher.write(&[1, 2, 3, 4]);
hasher.write(&[5, 6]);
# }
```

end up producing different hashes.

Thus to produce the same hash value, [`Hash`](../hash-trait/hash-trait.md) implementations must ensure
for equivalent items that exactly the same sequence of calls is made -- the
same methods with the same parameters in the same order.

## Examples

```rust
use std::hash::{DefaultHasher, Hasher};

let mut hasher = DefaultHasher::new();

hasher.write_u32(1989);
hasher.write_u8(11);
hasher.write_u8(9);
hasher.write(b"Huh?");

println!("Hash is {:x}!", hasher.finish());
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L312).
