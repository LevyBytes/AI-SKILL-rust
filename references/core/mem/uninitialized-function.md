# `std::mem::uninitialized` function

```rust
#[must_use]
pub unsafe fn uninitialized<T>() -> T
```

`std::mem::uninitialized`, also `core::mem::uninitialized`. Stable since 1.0.0. Deprecated since 1.39.0: use `mem::MaybeUninit` instead.

Bypasses Rust's normal memory-initialization checks by pretending to
produce a value of type `T`, while doing nothing at all.

**This function is deprecated.** Use [`MaybeUninit<T>`](maybe-uninit-union/maybe-uninit-union.md) instead.
It also might be slower than using `MaybeUninit<T>` due to mitigations that were put in place to
limit the potential harm caused by incorrect use of this function in legacy code.

The reason for deprecation is that the function basically cannot be used
correctly: it has the same effect as [`MaybeUninit::uninit().assume_init()`](maybe-uninit-union/new-and-uninit.md#uninit).
As the [`assume_init` documentation](maybe-uninit-union/assume-init.md) explains,
[the Rust compiler assumes](maybe-uninit-union/initialization-invariant.md#initialization-invariant) that values are properly initialized.

Truly uninitialized memory like what gets returned here
is special in that the compiler knows that it does not have a fixed value.
This makes it undefined behavior to have uninitialized data in a variable even
if that variable has an integer type.

Therefore, it is immediate undefined behavior to call this function on nearly all types,
including integer types and arrays of integer types, and even if the result is unused.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L794).
