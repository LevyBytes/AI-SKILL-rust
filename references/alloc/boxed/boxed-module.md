# `std::boxed` module

Module `std::boxed`, also `alloc::boxed`.

Stable since 1.0.0.

The `Box<T>` type for heap allocation.

[`Box<T>`](box-struct/box-struct.md), casually referred to as a 'box', provides the simplest form of
heap allocation in Rust. Boxes provide ownership for this allocation, and
drop their contents when they go out of scope. Boxes also ensure that they
never allocate more than `isize::MAX` bytes.

## Examples

Move a value from the stack to the heap by creating a [`Box`](box-struct/box-struct.md):

```rust
let val: u8 = 5;
let boxed: Box<u8> = Box::new(val);
```

Move a value from a [`Box`](box-struct/box-struct.md) back to the stack by [dereferencing](../../core/ops/deref-trait/deref-trait-and-example.md):

```rust
let boxed: Box<u8> = Box::new(5);
let val: u8 = *boxed;
```

Creating a recursive data structure:

```rust
# #[allow(dead_code)]
#[derive(Debug)]
enum List<T> {
    Cons(T, Box<List<T>>),
    Nil,
}

let list: List<i32> = List::Cons(1, Box::new(List::Cons(2, Box::new(List::Nil))));
println!("{list:?}");
```

This will print `Cons(1, Cons(2, Nil))`.

Recursive structures must be boxed, because if the definition of `Cons`
looked like this:

```rust,compile_fail,E0072
# enum List<T> {
Cons(T, List<T>),
# }
```

It wouldn't work. This is because the size of a `List` depends on how many
elements are in the list, and so we don't know how much memory to allocate
for a `Cons`. By introducing a [`Box<T>`](box-struct/box-struct.md), which has a defined size, we know how
big `Cons` needs to be.

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs).
