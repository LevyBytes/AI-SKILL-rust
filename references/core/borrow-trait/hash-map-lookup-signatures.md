# `Borrow`: how `HashMap` uses it in `insert` and `get`

## Examples

As a data collection, [`HashMap<K, V>`](../../std/collections/hash-map/hash-map-struct/hash-map-struct.md) owns both keys and values. If
the key’s actual data is wrapped in a managing type of some kind, it
should, however, still be possible to search for a value using a
reference to the key’s data. For instance, if the key is a string, then
it is likely stored with the hash map as a [`String`](../../alloc/string/string-struct/string-struct.md), while it should
be possible to search using a [`&str`](../primitive-types/str-type/str-type.md). Thus, `insert` needs to
operate on a `String` while `get` needs to be able to use a `&str`.

Slightly simplified, the relevant parts of `HashMap<K, V>` look like
this:

```rust
use std::borrow::Borrow;
use std::hash::Hash;

pub struct HashMap<K, V> {
    # marker: ::std::marker::PhantomData<(K, V)>,
    // fields omitted
}

impl<K, V> HashMap<K, V> {
    pub fn insert(&self, key: K, value: V) -> Option<V>
    where K: Hash + Eq
    {
        # unimplemented!()
        // ...
    }

    pub fn get<Q>(&self, k: &Q) -> Option<&V>
    where
        K: Borrow<Q>,
        Q: Hash + Eq + ?Sized
    {
        # unimplemented!()
        // ...
    }
}
```

The entire hash map is generic over a key type `K`. Because these keys
are stored with the hash map, this type has to own the key’s data.
When inserting a key-value pair, the map is given such a `K` and needs
to find the correct hash bucket and check if the key is already present
based on that `K`. It therefore requires `K: Hash + Eq`.

When searching for a value in the map, however, having to provide a
reference to a `K` as the key to search for would require to always
create such an owned value. For string keys, this would mean a `String`
value needs to be created just for the search for cases where only a
`str` is available.

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/borrow.rs#L158).
