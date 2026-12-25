# `std::boxed`: `into_iter` on boxed slices before and after the 2024 edition

## Editions

A special case exists for the implementation of `IntoIterator` for arrays on the Rust 2021
edition, as documented [here](../../core/primitive-types/array-type/array-type.md). Unfortunately, it was later found that a similar
workaround should be added for boxed slices, and this was applied in the 2024 edition.

Specifically, `IntoIterator` is implemented for `Box<[T]>` on all editions, but specific calls
to `into_iter()` for boxed slices will defer to the slice implementation on editions before
2024:

```rust,edition2021
// Rust 2015, 2018, and 2021:

# #![allow(boxed_slice_into_iter)] // override our `deny(warnings)`
let boxed_slice: Box<[i32]> = vec![0; 3].into_boxed_slice();

// This creates a slice iterator, producing references to each value.
for item in boxed_slice.into_iter().enumerate() {
    let (i, x): (usize, &i32) = item;
    println!("boxed_slice[{i}] = {x}");
}

// The `boxed_slice_into_iter` lint suggests this change for future compatibility:
for item in boxed_slice.iter().enumerate() {
    let (i, x): (usize, &i32) = item;
    println!("boxed_slice[{i}] = {x}");
}

// You can explicitly iterate a boxed slice by value using `IntoIterator::into_iter`
for item in IntoIterator::into_iter(boxed_slice).enumerate() {
    let (i, x): (usize, i32) = item;
    println!("boxed_slice[{i}] = {x}");
}
```

Similar to the array implementation, this may be modified in the future to remove this override,
and it's best to avoid relying on this edition-dependent behavior if you wish to preserve
compatibility with future versions of the compiler.

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs).
