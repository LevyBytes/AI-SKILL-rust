# `Hash`: `hash` and `hash_slice`

## `hash`

```rust
fn hash<H: Hasher>(&self, state: &mut H)
```

Required. Stable since 1.0.0.

Feeds this value into the given [`Hasher`](../hasher-trait/hasher-trait.md).

### Examples

```rust
use std::hash::{DefaultHasher, Hash, Hasher};

let mut hasher = DefaultHasher::new();
7920.hash(&mut hasher);
println!("Hash is {:x}!", hasher.finish());
```

## `hash_slice`

```rust
fn hash_slice<H: Hasher>(data: &[Self], state: &mut H)
where
    Self: Sized,
```

Provided. Stable since 1.3.0.

Feeds a slice of this type into the given [`Hasher`](../hasher-trait/hasher-trait.md).

This method is meant as a convenience, but its implementation is
also explicitly left unspecified. It isn't guaranteed to be
equivalent to repeated calls of [`hash`](#hash) and implementations of
[`Hash`](#hash) should keep that in mind and call [`hash`](#hash) themselves
if the slice isn't treated as a whole unit in the [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md)
implementation.

For example, a [`VecDeque`](../../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) implementation might naïvely call
[`as_slices`](../../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/as-slices-and-as-mut-slices.md#as_slices) and then [`hash_slice`](#hash_slice) on each slice, but this
is wrong since the two slices can change with a call to
[`make_contiguous`](../../../alloc/collections/vec-deque/vec-deque-struct/accessing-elements/make-contiguous.md) without affecting the [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md)
result. Since these slices aren't treated as singular
units, and instead part of a larger deque, this method cannot
be used.

### Examples

```rust
use std::hash::{DefaultHasher, Hash, Hasher};

let mut hasher = DefaultHasher::new();
let numbers = [6, 28, 496, 8128];
Hash::hash_slice(&numbers, &mut hasher);
println!("Hash is {:x}!", hasher.finish());
```

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L198).
