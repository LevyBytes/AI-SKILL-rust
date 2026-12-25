# `Vec`: `recycle`

```rust
pub fn recycle<U>(self) -> Vec<U, A>
where
    U: Recyclable<T>,
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_recycle`.

This clears out this `Vec` and recycles the allocation into a new `Vec`.
The item type of the resulting `Vec` needs to have the same size and
alignment as the item type of the original `Vec`.

## Examples

 ```rust
#![feature(vec_recycle, transmutability)]
let a: Vec<u8> = vec![0; 100];
let capacity = a.capacity();
let addr = a.as_ptr().addr();
let b: Vec<i8> = a.recycle();
assert_eq!(b.len(), 0);
assert_eq!(b.capacity(), capacity);
assert_eq!(b.as_ptr().addr(), addr);
```

The `Recyclable` bound prevents this method from being called when `T` and `U` have different sizes; e.g.:

 ```rust,compile_fail,E0277
#![feature(vec_recycle, transmutability)]
let vec: Vec<[u8; 2]> = Vec::new();
let _: Vec<[u8; 1]> = vec.recycle();
```

...or different alignments:

 ```rust,compile_fail,E0277
#![feature(vec_recycle, transmutability)]
let vec: Vec<[u16; 0]> = Vec::new();
let _: Vec<[u8; 0]> = vec.recycle();
```

However, due to temporary implementation limitations of `Recyclable`,
this method is not yet callable when `T` or `U` are slices, trait objects,
or other exotic types; e.g.:

```rust,compile_fail,E0277
#![feature(vec_recycle, transmutability)]
# let inputs = ["a b c", "d e f"];
# fn process(_: &[&str]) {}
let mut storage: Vec<&[&str]> = Vec::new();

for input in inputs {
    let mut buffer: Vec<&str> = storage.recycle();
    buffer.extend(input.split(" "));
    process(&buffer);
    storage = buffer.recycle();
}
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3462).
