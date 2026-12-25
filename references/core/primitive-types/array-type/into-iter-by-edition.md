# Primitive type `array`: `into_iter` in the 2015, 2018 and 2021 editions

## Editions

Prior to Rust 1.53, arrays did not implement [`IntoIterator`](../../iter/into-iterator-trait.md) by value, so the method call
`array.into_iter()` auto-referenced into a [slice iterator](../slice-type/iterating-with-iter-and-iter-mut.md#iter). Right now, the old
behavior is preserved in the 2015 and 2018 editions of Rust for compatibility, ignoring
[`IntoIterator`](../../iter/into-iterator-trait.md) by value. In the future, the behavior on the 2015 and 2018 edition
might be made consistent to the behavior of later editions.

```rust,edition2018
// Rust 2015 and 2018:

# #![allow(array_into_iter)] // override our `deny(warnings)`
let array: [i32; 3] = [0; 3];

// This creates a slice iterator, producing references to each value.
for item in array.into_iter().enumerate() {
    let (i, x): (usize, &i32) = item;
    println!("array[{i}] = {x}");
}

// The `array_into_iter` lint suggests this change for future compatibility:
for item in array.iter().enumerate() {
    let (i, x): (usize, &i32) = item;
    println!("array[{i}] = {x}");
}

// You can explicitly iterate an array by value using `IntoIterator::into_iter`
for item in IntoIterator::into_iter(array).enumerate() {
    let (i, x): (usize, i32) = item;
    println!("array[{i}] = {x}");
}
```

Starting in the 2021 edition, `array.into_iter()` uses `IntoIterator` normally to iterate
by value, and `iter()` should be used to iterate by reference like previous editions.

```rust,edition2021
// Rust 2021:

let array: [i32; 3] = [0; 3];

// This iterates by reference:
for item in array.iter().enumerate() {
    let (i, x): (usize, &i32) = item;
    println!("array[{i}] = {x}");
}

// This iterates by value:
for item in array.into_iter().enumerate() {
    let (i, x): (usize, i32) = item;
    println!("array[{i}] = {x}");
}
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
