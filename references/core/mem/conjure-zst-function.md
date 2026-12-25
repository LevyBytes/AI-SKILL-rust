# `std::mem::conjure_zst` function

```rust
pub const unsafe fn conjure_zst<T>() -> T
```

`std::mem::conjure_zst`, also `core::mem::conjure_zst`. Stable since 1.100.0; const since 1.100.0.

Create a fresh instance of the inhabited ZST type `T`.

Prefer this to [`zeroed`](zeroed-function.md) or [`uninitialized`](uninitialized-function.md) or [`transmute_copy`](transmute-copy-function.md)
in places where you know that `T` is zero-sized, but don't have a bound
(such as [`Default`](../default-trait/default-trait.md)) that would allow you to instantiate it using safe code.

If you're not sure whether `T` is an inhabited ZST, then you should be
using [`MaybeUninit`](maybe-uninit-union/maybe-uninit-union.md), not this function.

## Panics

If `size_of::<T>() != 0`.

## Safety

- `T` must be *[inhabited](../../language/appendices/glossary/values-size-alignment-arrays-and-initialization.md#inhabited)*, i.e. possible to construct. This means that types
  like zero-variant enums and [`!`](../primitive-types/never-type/never-type.md) are unsound to conjure.
- You must use the value only in ways which do not violate any *safety*
  invariants of the type.

While it's easy to create a *valid* instance of an inhabited ZST, since having
no bits in its representation means there's only one possible value, that
doesn't mean that it's always *sound* to do so.

For example, a library could design zero-sized tokens that are `!Default + !Clone`, limiting
their creation to functions that initialize some state or establish a scope. Conjuring such a
token could break invariants and lead to unsoundness.

## Examples

```rust
use std::mem::conjure_zst;

assert_eq!(unsafe { conjure_zst::<()>() }, ());
assert_eq!(unsafe { conjure_zst::<[i32; 0]>() }, []);
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1714).
