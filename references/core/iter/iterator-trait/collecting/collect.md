# `Iterator`: `collect`

```rust
#[must_use = "if you really need to exhaust the iterator, consider `.for_each(drop)` instead"]
fn collect<B: FromIterator<Self::Item>>(self) -> B
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Transforms an iterator into a collection.

`collect()` takes ownership of an iterator and produces whichever
collection type you request. The iterator itself carries no knowledge of
the eventual container; the target collection is chosen entirely by the
type you ask `collect()` to return. This makes `collect()` one of the
more powerful methods in the standard library, and it shows up in a wide
variety of contexts.

The most basic pattern in which `collect()` is used is to turn one
collection into another. You take a collection, call [`iter`](../advancing/next.md) on it,
do a bunch of transformations, and then `collect()` at the end.

`collect()` can also create instances of types that are not typical
collections. For example, a [`String`](../../../../alloc/string/string-struct/string-struct.md) can be built from [`char`](../../../primitive-types/char-type/char-type.md)s,
and an iterator of [`Result<T, E>`](../../../result/result-enum/result-enum.md) items can be collected
into `Result<Collection<T>, E>`. See the examples below for more.

Because `collect()` is so general, it can cause problems with type
inference. As such, `collect()` is one of the few times you'll see
the syntax affectionately known as the 'turbofish': `::<>`. This
helps the inference algorithm understand specifically which collection
you're trying to collect into.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2073).
