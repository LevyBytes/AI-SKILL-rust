# `BTreeSet`: creating an empty set with `new`, `new_in` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> BTreeSet<T>
```

`impl<T> BTreeSet<T>`. Stable since 1.0.0; const since 1.66.0.

Makes a new, empty `BTreeSet`.

Does not allocate anything on its own.

### Examples

```rust
# #![allow(unused_mut)]
use std::collections::BTreeSet;

let mut set: BTreeSet<i32> = BTreeSet::new();
```

## `new_in`

```rust
#[must_use]
pub const fn new_in(alloc: A) -> BTreeSet<T, A>
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Nightly-only: `btreemap_alloc`.

Makes a new `BTreeSet` with a reasonable choice of B.

### Examples

```rust
# #![allow(unused_mut)]
# #![feature(btreemap_alloc)]

use std::collections::BTreeSet;
use std::alloc::Global;

let set: BTreeSet<i32> = BTreeSet::new_in(Global);
```

## `Default` for `BTreeSet<T>`

```rust
impl<T> Default for BTreeSet<T> {
    fn default() -> BTreeSet<T>;
}
```

Stable since 1.0.0.

Creates an empty `BTreeSet`.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L344).
