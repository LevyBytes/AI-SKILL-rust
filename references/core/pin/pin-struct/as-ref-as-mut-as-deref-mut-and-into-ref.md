# `Pin`: reborrowing with `as_ref`, `as_mut`, `as_deref_mut` and `into_ref`

## `as_ref`

```rust
pub fn as_ref(&self) -> Pin<&Ptr::Target>
where
    Ptr: Deref,
```

`impl<Ptr: Deref> Pin<Ptr>`. Stable since 1.33.0; const is nightly-only: `const_convert`.

Gets a shared reference to the pinned value this [`Pin`](pin-struct.md) points to.

This is a generic method to go from `&Pin<Pointer<T>>` to `Pin<&T>`.
It is safe because, as part of the contract of `Pin::new_unchecked`,
the pointee cannot move after `Pin<Pointer<T>>` got created.
"Malicious" implementations of `Pointer::Deref` are likewise
ruled out by the contract of `Pin::new_unchecked`.

## `as_mut`

```rust
pub fn as_mut(&mut self) -> Pin<&mut Ptr::Target>
where
    Ptr: DerefMut,
```

`impl<Ptr: DerefMut> Pin<Ptr>`. Stable since 1.33.0; const is nightly-only: `const_convert`.

Gets a mutable reference to the pinned value this `Pin<Ptr>` points to.

This is a generic method to go from `&mut Pin<Pointer<T>>` to `Pin<&mut T>`.
It is safe because, as part of the contract of `Pin::new_unchecked`,
the pointee cannot move after `Pin<Pointer<T>>` got created.
"Malicious" implementations of `Pointer::DerefMut` are likewise
ruled out by the contract of `Pin::new_unchecked`.

This method is useful when doing multiple calls to functions that consume the
pinning pointer.

### Example

```rust
use std::pin::Pin;

# struct Type {}
impl Type {
    fn method(self: Pin<&mut Self>) {
        // do something
    }

    fn call_method_twice(mut self: Pin<&mut Self>) {
        // `method` consumes `self`, so reborrow the `Pin<&mut Self>` via `as_mut`.
        self.as_mut().method();
        self.as_mut().method();
    }
}
```

## `as_deref_mut`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn as_deref_mut(self: Pin<&mut Self>) -> Pin<&mut Ptr::Target>
where
    Ptr: DerefMut,
```

`impl<Ptr: DerefMut> Pin<Ptr>`. Stable since 1.84.0; const is nightly-only: `const_convert`.

Gets `Pin<&mut T>` to the underlying pinned value from this nested `Pin`-pointer.

This is a generic method to go from `Pin<&mut Pin<Pointer<T>>>` to `Pin<&mut T>`. It is
safe because the existence of a `Pin<Pointer<T>>` ensures that the pointee, `T`, cannot
move in the future, and this method does not enable the pointee to move. "Malicious"
implementations of `Ptr::DerefMut` are likewise ruled out by the contract of
`Pin::new_unchecked`.

## `into_ref`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn into_ref(self) -> Pin<&'a T>
```

`impl<'a, T: ?Sized> Pin<&'a mut T>`. Stable since 1.33.0; const since 1.84.0.

Converts this `Pin<&mut T>` into a `Pin<&T>` with the same lifetime.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1365).
