# Primitive type `array`: writing `into_iter` code that works in every edition

Future language versions might start treating the `array.into_iter()`
syntax on editions 2015 and 2018 the same as on edition 2021. So code using
those older editions should still be written with this change in mind, to
prevent breakage in the future. The safest way to accomplish this is to
avoid the `into_iter` syntax on those editions. If an edition update is not
viable/desired, there are multiple alternatives:

* use `iter`, equivalent to the old behavior, creating references
* use [`IntoIterator::into_iter`](../../iter/into-iterator-item-and-into-iter.md#into_iter), equivalent to the post-2021 behavior (Rust 1.53+)
* replace `for ... in array.into_iter() {` with `for ... in array {`,
  equivalent to the post-2021 behavior (Rust 1.53+)

```rust,edition2018
// Rust 2015 and 2018:

let array: [i32; 3] = [0; 3];

// This iterates by reference:
for item in array.iter() {
    let x: &i32 = item;
    println!("{x}");
}

// This iterates by value:
for item in IntoIterator::into_iter(array) {
    let x: i32 = item;
    println!("{x}");
}

// This iterates by value:
for item in array {
    let x: i32 = item;
    println!("{x}");
}

// IntoIter can also start a chain.
// This iterates by value:
for item in IntoIterator::into_iter(array).enumerate() {
    let (i, x): (usize, i32) = item;
    println!("array[{i}] = {x}");
}
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
