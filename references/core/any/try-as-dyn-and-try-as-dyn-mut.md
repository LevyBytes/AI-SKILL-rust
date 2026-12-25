# `std::any::try_as_dyn` and `try_as_dyn_mut`

## `std::any::try_as_dyn` function

```rust
#[must_use]
pub const fn try_as_dyn<'a, T: ?Sized + 'a, U: TryAsDynCompatible<'a> + ?Sized>(
    t: &T,
) -> Option<&U>
```

`std::any::try_as_dyn`, also `core::any::try_as_dyn`. Nightly-only: `try_as_dyn`.

Returns `Some(&U)` if `T` can be coerced to the dyn trait type `U`. Otherwise, it returns `None`.

This function is implemented on a best-effort basis. It is not always possible to determine
whether a generic type implements a trait; thus, this function may produce false negatives,
returning `None` even when `T` implements the requested trait.

`try_as_dyn` is guaranteed to return `None` if `T` does *not* implement the requested trait, but
it is never guaranteed to return `Some`. It is intended  to be used for performance
optimizations and debugging, and `try_as_dyn` succeeding for a particular type should never be
relied upon for correctness (i.e. callers must behave correctly even if `try_as_dyn` spuriously
returns `None`).

## Compile-time failures

Determining whether `T` can be coerced to the dyn trait type `U` requires compiler trait resolution.
In some cases, that resolution can exceed the recursion limit,
and compilation will fail instead of this function returning `None`.

The input type `T` must outlive the lifetime `'a` on the `dyn Trait + 'a`.
This is basically the same rule that forbids `let x: &dyn Trait + 'static = &&some_local_variable;`
So if you see borrow check errors around `try_as_dyn`, think about whether a normal unsizing
coercion would be possible at all if you were using concrete types or had bounds on the input type.

## `try_as_dyn_mut`

```rust
#[must_use]
pub const fn try_as_dyn_mut<'a, T: ?Sized + 'a, U: TryAsDynCompatible<'a> + ?Sized>(
    t: &mut T,
) -> Option<&mut U>
```

`std::any::try_as_dyn_mut`, also `core::any::try_as_dyn_mut`. Nightly-only: `try_as_dyn`.

Returns `Some(&mut U)` if `T` can be coerced to the dyn trait type `U`. Otherwise, it returns `None`.

See documentation of try_as_dyn for details about the behaviour and limitations.

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L1153).
