# `std::marker::PhantomData` struct: purpose and layout

## `std::marker::PhantomData` struct

```rust
pub struct PhantomData<T: PointeeSized>;
```

`std::marker::PhantomData`, also `core::marker::PhantomData`.

Stable since 1.0.0.

Zero-sized type used to mark things that "act like" they own a `T`.

Adding a `PhantomData<T>` field to your type tells the compiler that your
type acts as though it stores a value of type `T`, even though it doesn't
really. This information is used when computing certain safety properties.

For a more in-depth explanation of how to use `PhantomData<T>`, please see
[the Nomicon](../../../unsafe-rust/ownership/phantom-data/phantom-data.md).

## A ghastly note 👻👻👻

Though they both have scary names, `PhantomData` and 'phantom types' are
related, but not identical. A phantom type parameter is simply a type
parameter which is never used. In Rust, this often causes the compiler to
complain, and the solution is to add a "dummy" use by way of `PhantomData`.

## Layout

For all `T`, the following are guaranteed:

* `size_of::<PhantomData<T>>() == 0`
* `align_of::<PhantomData<T>>() == 1`

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L811).
