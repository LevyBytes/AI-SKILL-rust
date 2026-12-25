# `Layout`: the layout of a type or value with `new`, `for_value` and `for_value_raw`

## `new`

```rust
#[must_use]
pub const fn new<T>() -> Self
```

`impl Layout`. Stable since 1.28.0; const since 1.42.0.

Constructs a `Layout` suitable for holding a value of type `T`.

## `for_value`

```rust
#[must_use]
pub const fn for_value<T: ?Sized>(t: &T) -> Self
```

`impl Layout`. Stable since 1.28.0; const since 1.85.0.

Produces layout describing a record that could be used to
allocate backing structure for `T` (which could be a trait
or other unsized type like a slice).

## `for_value_raw`

```rust
#[must_use]
pub const unsafe fn for_value_raw<T: ?Sized>(val: *const T) -> Self
```

`impl Layout`. Stable since 1.99.0; const since 1.99.0.

Produces layout describing a record that could be used to
allocate backing structure for `T` (which could be a trait
or other unsized type like a slice).

### Safety

This function is safe to call if the pointer is safe to reborrow as `&T`
(in which case you could also call [`for_value`](#for_value)).
Otherwise, the following conditions must hold:

- [When the call is safe for a `Sized` type and for each kind of unsized tail](../../mem/size-of-val-raw-function.md#safety).

[What *unsized tail* means here](../../mem/size-of-val-raw-function.md#safety).

[The call is allowed wherever `val` may become a shared reference](../../mem/size-of-val-raw-function.md#safety).

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L206).
