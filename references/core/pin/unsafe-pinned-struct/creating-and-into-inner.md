# `UnsafePinned`: `new`, `Default`, `From` and `into_inner`

## `new`

```rust
#[must_use]
pub const fn new(value: T) -> Self
```

`impl<T> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Constructs a new instance of `UnsafePinned` which will wrap the specified value.

All access to the inner value through `&UnsafePinned<T>` or `&mut UnsafePinned<T>` or
`Pin<&mut UnsafePinned<T>>` requires `unsafe` code.

## `into_inner`

```rust
#[must_use]
pub const fn into_inner(self) -> T
```

`impl<T> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Unwraps the value, consuming this `UnsafePinned`.

## `Default` for `UnsafePinned<T>`

```rust
impl<T: Default> Default for UnsafePinned<T> {
    fn default() -> Self;
}
```

Nightly-only: `unsafe_pinned`.

Creates an `UnsafePinned`, with the `Default` value for T.

## `From<T>` for `UnsafePinned<T>`

```rust
impl<T> From<T> for UnsafePinned<T> {
    fn from(value: T) -> Self;
}
```

Nightly-only: `unsafe_pinned`; const is nightly-only: `const_convert`.

Creates a new `UnsafePinned<T>` containing the given value.

Source: [`unsafe_pinned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin/unsafe_pinned.rs#L54).
