# `Copy`: by derive or by hand

## How can I implement `Copy`?

There are two ways to implement `Copy` on your type. The simplest is to use `derive`:

```rust
#[derive(Copy, Clone)]
struct MyStruct;
```

You can also implement `Copy` and `Clone` manually:

```rust
struct MyStruct;

impl Copy for MyStruct { }

impl Clone for MyStruct {
    fn clone(&self) -> MyStruct {
        *self
    }
}
```

There is a small difference between the two. The `derive` strategy will also place a `Copy`
bound on type parameters:

```rust
#[derive(Clone)]
struct MyStruct<T>(T);

impl<T: Copy> Copy for MyStruct<T> { }
```

This isn't always desired. For example, shared references (`&T`) can be copied regardless of
whether `T` is `Copy`. Likewise, a generic struct containing markers such as [`PhantomData`](../phantom-data-struct/phantom-data-struct-and-layout.md)
could potentially be duplicated with a bit-wise copy.

## `Copy` derive macro

```rust
#[derive(Copy)]
```

`core::marker::Copy`. Stable since 1.38.0.

Derive macro generating an impl of the trait `Copy`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L454).
