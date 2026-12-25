# `MaybeDangling`: `as_ref` and `as_mut`

## `as_ref`

```rust
pub const fn as_ref(&self) -> &P
```

`impl<P: ?Sized> MaybeDangling<P>`. Nightly-only: `maybe_dangling`.

Returns a reference to the inner value.

Note that this is UB if the inner value is currently dangling.

## `as_mut`

```rust
pub const fn as_mut(&mut self) -> &mut P
```

`impl<P: ?Sized> MaybeDangling<P>`. Nightly-only: `maybe_dangling`.

Returns a mutable reference to the inner value.

Note that this is UB if the inner value is currently dangling.

Source: [`maybe_dangling.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_dangling.rs#L88).
