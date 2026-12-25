# `std::hash_map` macro

```rust
macro_rules! hash_map {
    () => { ... };
    ( $( $key:expr => $value:expr ),* $(,)? ) => { ... };
}
```

`std::hash_map`. Nightly-only: `hash_map_macro`.

 Creates a [`HashMap`](../collections/hash-map/hash-map-struct/hash-map-struct.md) containing the arguments.

 `hash_map!` allows specifying the entries that make
 up the [`HashMap`](../collections/hash-map/hash-map-struct/hash-map-struct.md) where the key and value are separated by a `=>`.

 The entries are separated by commas with a trailing comma being allowed.

 It is semantically equivalent to using repeated [`HashMap::insert`](../collections/hash-map/hash-map-struct/insert-and-try-insert.md#insert)
 on a newly created hashmap.

 `hash_map!` will attempt to avoid repeated reallocations by
 using [`HashMap::with_capacity`](../collections/hash-map/hash-map-struct/new-and-with-capacity.md#with_capacity).

## Examples

 ```rust
 #![feature(hash_map_macro)]
 use std::hash_map;

 let map = hash_map! {
     "key" => "value",
     "key1" => "value1"
 };

 assert_eq!(map.get("key"), Some(&"value"));
 assert_eq!(map.get("key1"), Some(&"value1"));
 assert!(map.get("brrrrrrooooommm").is_none());
 ```

 And with a trailing comma

```rust
 #![feature(hash_map_macro)]
 use std::hash_map;

 let map = hash_map! {
     "key" => "value", // notice the ,
 };

 assert_eq!(map.get("key"), Some(&"value"));
 ```

 The key and value are moved into the HashMap.

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/macros.rs#L451).
