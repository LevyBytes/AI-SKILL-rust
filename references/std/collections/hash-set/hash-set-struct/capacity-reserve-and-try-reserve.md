# `HashSet`: `capacity`, `reserve` and `try_reserve`

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.0.0.

Returns the number of elements the set can hold without reallocating.

### Examples

```rust
use std::collections::HashSet;
let set: HashSet<i32> = HashSet::with_capacity(100);
assert!(set.capacity() >= 100);
```

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Reserves capacity for at least `additional` more elements to be inserted
in the `HashSet`. The collection may reserve more space to speculatively
avoid frequent reallocations. After calling `reserve`,
capacity will be greater than or equal to `self.len() + additional`.
Does nothing if capacity is already sufficient.

### Panics

Panics if the new allocation size overflows `usize`.

### Examples

```rust
use std::collections::HashSet;
let mut set: HashSet<i32> = HashSet::new();
set.reserve(10);
assert!(set.capacity() >= 10);
```

## `try_reserve`

```rust
pub fn try_reserve(&mut self, additional: usize) -> Result<(), TryReserveError>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.57.0.

Tries to reserve capacity for at least `additional` more elements to be inserted
in the `HashSet`. The collection may reserve more space to speculatively
avoid frequent reallocations. After calling `try_reserve`,
capacity will be greater than or equal to `self.len() + additional` if
it returns `Ok(())`.
Does nothing if capacity is already sufficient.

### Errors

If the capacity overflows, or the allocator reports a failure, then an error
is returned.

### Examples

```rust
use std::collections::HashSet;
let mut set: HashSet<i32> = HashSet::new();
set.try_reserve(10).expect("why is the test harness OOMing on a handful of bytes?");
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L359).
