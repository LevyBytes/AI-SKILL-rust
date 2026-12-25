# `HashMap`: a phone book

Where vectors store values by an integer index, `HashMap`s store values by key.
`HashMap` keys can be booleans, integers, strings,
or any other type that implements the `Eq` and `Hash` traits.
More on this in the next section.

Like vectors, `HashMap`s are growable, but HashMaps can also shrink themselves
when they have excess space.
You can create a HashMap with a certain starting capacity using
`HashMap::with_capacity(uint)`, or use `HashMap::new()` to get a HashMap
with a default initial capacity (recommended).

The full example is in [hash-map-example.rs](../../../assets/by-example/hash-map-example.rs), 43 lines. It is marked `editable` upstream.

For more information on how hashing and hash maps
(sometimes called hash tables) work, have a look at
[Hash Table Wikipedia](https://en.wikipedia.org/wiki/Hash_table)

Source: [`hash`](https://doc.rust-lang.org/1.100.1/rust-by-example/std/hash.html).
