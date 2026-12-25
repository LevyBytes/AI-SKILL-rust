# `Option`: using it as an iterator

## Iterating over `Option`

An [`Option`](option-enum/option-enum.md) can be iterated over. This can be helpful if you need an
iterator that is conditionally empty. The iterator will either produce
a single value (when the [`Option`](option-enum/option-enum.md) is [`Some`](option-enum/option-enum.md)), or produce no values
(when the [`Option`](option-enum/option-enum.md) is [`None`](option-enum/option-enum.md)). For example, [`into_iter`](option-enum/iter-iter-mut-and-into-iterator.md) acts like
[`once(v)`](../iter/sources/once-function-and-struct.md#once) if the [`Option`](option-enum/option-enum.md) is [`Some(v)`](option-enum/option-enum.md), and like [`empty()`](../iter/sources/empty-function-and-struct.md#empty) if
the [`Option`](option-enum/option-enum.md) is [`None`](option-enum/option-enum.md).

Iterators over [`Option<T>`](option-enum/option-enum.md) come in three types:

* [`into_iter`](option-enum/iter-iter-mut-and-into-iterator.md) consumes the [`Option`](option-enum/option-enum.md) and produces the contained
  value
* [`iter`](option-enum/iter-iter-mut-and-into-iterator.md#iter) produces an immutable reference of type `&T` to the
  contained value
* [`iter_mut`](option-enum/iter-iter-mut-and-into-iterator.md#iter_mut) produces a mutable reference of type `&mut T` to the
  contained value

An iterator over [`Option`](option-enum/option-enum.md) can be useful when chaining iterators, for
example, to conditionally insert items. (It's not always necessary to
explicitly call an iterator constructor: many [`Iterator`](../iter/iterator-trait/iterator-trait-and-item.md) methods that
accept other iterators will also accept iterable types that implement
[`IntoIterator`](../iter/into-iterator-trait.md), which includes [`Option`](option-enum/option-enum.md).)

```rust
let yep = Some(42);
let nope = None;
// chain() already calls into_iter(), so we don't have to do so
let nums: Vec<i32> = (0..4).chain(yep).chain(4..8).collect();
assert_eq!(nums, [0, 1, 2, 3, 42, 4, 5, 6, 7]);
let nums: Vec<i32> = (0..4).chain(nope).chain(4..8).collect();
assert_eq!(nums, [0, 1, 2, 3, 4, 5, 6, 7]);
```

One reason to chain iterators in this way is that a function returning
`impl Iterator` must have all possible return values be of the same
concrete type. Chaining an iterated [`Option`](option-enum/option-enum.md) can help with that.

```rust
fn make_iter(do_insert: bool) -> impl Iterator<Item = i32> {
    // Explicit returns to illustrate return types matching
    match do_insert {
        true => return (0..4).chain(Some(42)).chain(4..8),
        false => return (0..4).chain(None).chain(4..8),
    }
}
println!("{:?}", make_iter(true).collect::<Vec<_>>());
println!("{:?}", make_iter(false).collect::<Vec<_>>());
```

If we try to do the same thing, but using [`once()`](../iter/sources/once-function-and-struct.md#once) and [`empty()`](../iter/sources/empty-function-and-struct.md#empty),
we can't return `impl Iterator` anymore because the concrete types of
the return values differ.

```rust,compile_fail,E0308
# use std::iter::{empty, once};
// This won't compile because all possible returns from the function
// must have the same concrete type.
fn make_iter(do_insert: bool) -> impl Iterator<Item = i32> {
    // Explicit returns to illustrate return types not matching
    match do_insert {
        true => return (0..4).chain(once(42)).chain(4..8),
        false => return (0..4).chain(empty()).chain(4..8),
    }
}
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
