# `MaybeDangling`: `new` and `into_inner`

## `new`

```rust
pub const fn new(x: P) -> Self
where
    P: Sized,
```

`impl<P: ?Sized> MaybeDangling<P>`. Nightly-only: `maybe_dangling`.

Wraps a value in a `MaybeDangling`, allowing it to dangle.

## `into_inner`

```rust
pub const fn into_inner(self) -> P
where
    P: Sized,
```

`impl<P: ?Sized> MaybeDangling<P>`. Nightly-only: `maybe_dangling`.

Extracts the value from the `MaybeDangling` container.

Note that this is UB if the inner value is currently dangling.

Source: [`maybe_dangling.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_dangling.rs#L78).
