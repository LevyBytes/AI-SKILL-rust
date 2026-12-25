# `HashMap`: `capacity`, `reserve` and `try_reserve`

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

Returns the number of elements the map can hold without reallocating.

This number is a lower bound; the `HashMap<K, V>` might be able to hold
more, but is guaranteed to be able to hold at least this many.

### Examples

```rust
use std::collections::HashMap;
let map: HashMap<i32, i32> = HashMap::with_capacity(100);
assert!(map.capacity() >= 100);
```

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Reserves capacity for at least `additional` more elements to be inserted
in the `HashMap`. The collection may reserve more space to speculatively
avoid frequent reallocations. After calling `reserve`,
capacity will be greater than or equal to `self.len() + additional`.
Does nothing if capacity is already sufficient.

### Panics

Panics if the new allocation size overflows [`usize`](../../../../core/primitive-types/integer-types/unsigned-types.md).

### Examples

```rust
use std::collections::HashMap;
let mut map: HashMap<&str, i32> = HashMap::new();
map.reserve(10);
```

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.57.0.

Tries to reserve capacity for at least `additional` more elements to be inserted
in the `HashMap`. The collection may reserve more space to speculatively
avoid frequent reallocations. After calling `try_reserve`,
capacity will be greater than or equal to `self.len() + additional` if
it returns `Ok(())`.
Does nothing if capacity is already sufficient.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, isize> = HashMap::new();
map.try_reserve(10).expect("why is the test harness OOMing on a handful of bytes?");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L483).
