# `std::ptr::NonNull` struct

`std::ptr::NonNull`, also `core::ptr::NonNull`.

```rust
#[repr(transparent)]
pub struct NonNull<T: PointeeSized> { /* private fields */ }
```

Stable since 1.25.0.

`*mut T` but non-zero and [covariant](../../../language/type-system/subtyping.md).

This is often the correct thing to use when building data structures using
raw pointers, but is ultimately more dangerous to use because of its additional
properties. If you're not sure if you should use `NonNull<T>`, just use `*mut T`!

Unlike `*mut T`, the pointer must always be non-null, even if the pointer
is never dereferenced. This is so that enums may use this forbidden value
as a discriminant -- `Option<NonNull<T>>` has the same size as `*mut T`.
However the pointer may still dangle if it isn't dereferenced.

Unlike `*mut T`, `NonNull<T>` is covariant over `T`. This is usually the correct
choice for most data structures and safe abstractions, such as `Box`, `Rc`, `Arc`, `Vec`,
and `LinkedList`.

In rare cases, if your type exposes a way to mutate the value of `T` through a `NonNull<T>`,
and you need to prevent unsoundness from variance (for example, if `T` could be a reference
with a shorter lifetime), you should add a field to make your type invariant, such as
`PhantomData<Cell<T>>` or `PhantomData<&'a mut T>`.

Example of a type that must be invariant:

```rust
use std::cell::Cell;
use std::marker::PhantomData;
struct Invariant<T> {
    ptr: std::ptr::NonNull<T>,
    _invariant: PhantomData<Cell<T>>,
}
```

Notice that `NonNull<T>` has a `From` instance for `&T`. However, this does
not change the fact that mutating through a (pointer derived from a) shared
reference is undefined behavior unless the mutation happens inside an
[`UnsafeCell<T>`](../../cell/unsafe-cell-struct/unsafe-cell-struct.md). The same goes for creating a mutable reference from a shared
reference. When using this `From` instance without an `UnsafeCell<T>`,
it is your responsibility to ensure that `as_mut` is never called, and `as_ptr`
is never used for mutation.

## Layout

`NonNull<T>` is guaranteed to have the same layout and bit validity as `*mut T`
with the exception that a null pointer is invalid.
`Option<NonNull<T>>` is guaranteed to be ABI-compatible with `*mut T`, including in
FFI.

Thanks to the [null pointer optimization](../../option/representation.md#representation),
`NonNull<T>` and `Option<NonNull<T>>`
are guaranteed to have the same size and alignment:

```rust
use std::ptr::NonNull;

assert_eq!(size_of::<NonNull<i16>>(), size_of::<Option<NonNull<i16>>>());
assert_eq!(align_of::<NonNull<i16>>(), align_of::<Option<NonNull<i16>>>());

assert_eq!(size_of::<NonNull<str>>(), size_of::<Option<NonNull<str>>>());
assert_eq!(align_of::<NonNull<str>>(), align_of::<Option<NonNull<str>>>());
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L79).
