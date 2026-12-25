# `pointer`: `guaranteed_ne` on `*const T` and `*mut T`

## `guaranteed_ne` for `*const T`

```rust
pub const fn guaranteed_ne(self, other: *const T) -> Option<bool>
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Nightly-only: `const_raw_ptr_comparison`; const is nightly-only: `const_raw_ptr_comparison`.

Returns whether two pointers are guaranteed to be inequal.

At runtime this function behaves like `Some(self != other)`.
However, in some contexts (e.g., compile-time evaluation),
it is not always possible to determine inequality of two pointers, so this function may
spuriously return `None` for pointers that later actually turn out to have its inequality known.
But when it returns `Some`, the pointers' inequality is guaranteed to be known.

The return value may change from `Some` to `None` and vice versa depending on the compiler
version and unsafe code must not
rely on the result of this function for soundness. It is suggested to only use this function
for performance optimizations where spurious `None` return values by this function do not
affect the outcome, but just the performance.
The consequences of using this method to make runtime and compile-time code behave
differently have not been explored. This method should not be used to introduce such
differences, and it should also not be stabilized before we have a better understanding
of this issue.

## `guaranteed_ne` for `*mut T`

```rust
pub const fn guaranteed_ne(self, other: *mut T) -> Option<bool>
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `const_raw_ptr_comparison`; const is nightly-only: `const_raw_ptr_comparison`.

Returns whether two pointers are guaranteed to be inequal.

At runtime this function behaves like `Some(self != other)`.
However, in some contexts (e.g., compile-time evaluation),
it is not always possible to determine inequality of two pointers, so this function may
spuriously return `None` for pointers that later actually turn out to have its inequality known.
But when it returns `Some`, the pointers' inequality is guaranteed to be known.

The return value may change from `Some` to `None` and vice versa depending on the compiler
version and unsafe code must not
rely on the result of this function for soundness. It is suggested to only use this function
for performance optimizations where spurious `None` return values by this function do not
affect the outcome, but just the performance.
The consequences of using this method to make runtime and compile-time code behave
differently have not been explored. This method should not be used to introduce such
differences, and it should also not be stabilized before we have a better understanding
of this issue.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L806), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
