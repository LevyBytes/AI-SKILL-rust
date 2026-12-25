# `Iterator`: `collect_into`

```rust
fn collect_into<E: Extend<Self::Item>>(self, collection: &mut E) -> &mut E
where
    Self: Sized,
```

Provided. Nightly-only: `iter_collect_into`.

Collects all the items from an iterator into a collection.

This method consumes the iterator and adds all its items to the
passed collection. The collection is then returned, so the call chain
can be continued.

This is useful when you already have a collection and want to add
the iterator items to it.

This method is a convenience method to call [Extend::extend](../../extend-trait.md),
but instead of being called on a collection, it's called on an iterator.

## Examples

Basic usage:

```rust
#![feature(iter_collect_into)]

let a = [1, 2, 3];
let mut vec: Vec::<i32> = vec![0, 1];

a.iter().map(|x| x * 2).collect_into(&mut vec);
a.iter().map(|x| x * 10).collect_into(&mut vec);

assert_eq!(vec, vec![0, 1, 2, 4, 6, 10, 20, 30]);
```

`Vec` can have a manual set capacity to avoid reallocating it:

```rust
#![feature(iter_collect_into)]

let a = [1, 2, 3];
let mut vec: Vec::<i32> = Vec::with_capacity(6);

a.iter().map(|x| x * 2).collect_into(&mut vec);
a.iter().map(|x| x * 10).collect_into(&mut vec);

assert_eq!(6, vec.capacity());
assert_eq!(vec, vec![2, 4, 6, 10, 20, 30]);
```

The returned mutable reference can be used to continue the call chain:

```rust
#![feature(iter_collect_into)]

let a = [1, 2, 3];
let mut vec: Vec::<i32> = Vec::with_capacity(6);

let count = a.iter().collect_into(&mut vec).iter().count();

assert_eq!(count, vec.len());
assert_eq!(vec, vec![1, 2, 3]);

let count = a.iter().collect_into(&mut vec).iter().count();

assert_eq!(count, vec.len());
assert_eq!(vec, vec![1, 2, 3, 1, 2, 3]);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2234).
