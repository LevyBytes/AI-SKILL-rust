# `std::iter`: the core of `Iterator` and implementing your own

## Iterator

The heart and soul of this module is the [`Iterator`](iterator-trait/iterator-trait-and-item.md) trait. The core of
[`Iterator`](iterator-trait/iterator-trait-and-item.md) looks like this:

```rust
trait Iterator {
    type Item;
    fn next(&mut self) -> Option<Self::Item>;
}
```

An iterator has a method, [`next`](iterator-trait/advancing/next.md), which when called, returns an
[`Option<Item>`](../option/option-enum/option-enum.md). Calling [`next`](iterator-trait/advancing/next.md) will return [`Some(Item)`](../option/option-enum/option-enum.md) as long as there
are elements, and once they've all been exhausted, will return `None` to
indicate that iteration is finished. Individual iterators may choose to
resume iteration, and so calling [`next`](iterator-trait/advancing/next.md) again may or may not eventually
start returning [`Some(Item)`](../option/option-enum/option-enum.md) again at some point (for example, see [`TryIter`](../../std/sync/mpsc/try-iter-struct.md)).

[`Iterator`](iterator-trait/iterator-trait-and-item.md)'s full definition includes a number of other methods as well,
but they are default methods, built on top of [`next`](iterator-trait/advancing/next.md), and so you get
them for free.

Iterators are also composable, and it's common to chain them together to do
more complex forms of processing. See the [Adapters](adapters.md#adapters) section
below for more details.

## Implementing Iterator

Creating an iterator of your own involves two steps: creating a `struct` to
hold the iterator's state, and then implementing [`Iterator`](iterator-trait/iterator-trait-and-item.md) for that `struct`.
This is why there are so many `struct`s in this module: there is one for
each iterator and iterator adapter.

Let's make an iterator named `Counter` which counts from `1` to `5`:

The full example is in [iterator-trait-and-implementing-one-example.rs](../../../assets/core/iterator-trait-and-implementing-one-example.rs), 46 lines.

Calling [`next`](iterator-trait/advancing/next.md) this way gets repetitive. Rust has a construct which can
call [`next`](iterator-trait/advancing/next.md) on your iterator, until it reaches `None`. Let's go over that next.

Also note that `Iterator` provides a default implementation of methods such as `nth` and `fold`
which call `next` internally. However, it is also possible to write a custom implementation of
methods like `nth` and `fold` if an iterator can compute them more efficiently without calling
`next`.

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
