# `UnsafeCell`: memory layout

## Memory layout

`UnsafeCell<T>` has the same in-memory representation as its inner type `T`. A consequence
of this guarantee is that it is possible to convert between `T` and `UnsafeCell<T>`.
Special care has to be taken when converting a nested `T` inside of an `Outer<T>` type
to an `Outer<UnsafeCell<T>>` type: this is not sound when the `Outer<T>` type enables [niche](https://rust-lang.github.io/unsafe-code-guidelines/glossary.html#niche)
optimizations. For example, the type `Option<NonNull<u8>>` is typically 8 bytes large on
64-bit platforms, but the type `Option<UnsafeCell<NonNull<u8>>>` takes up 16 bytes of space.
Therefore this is not a valid conversion, despite `NonNull<u8>` and `UnsafeCell<NonNull<u8>>>`
having the same memory layout. This is because `UnsafeCell` disables niche optimizations in
order to avoid its interior mutability property from spreading from `T` into the `Outer` type,
thus this can cause distortions in the type size in these cases.

The following examples make use of this guarantee:

```rust
# use std::cell::UnsafeCell;
/// # Safety
/// The caller must not call `get_mut_unchecked` again (on any alias of `ptr`) for the duration
/// of the lifetime of the returned reference.
unsafe fn get_mut_unchecked<T>(ptr: &UnsafeCell<T>) -> &mut T {
  let t = ptr as *const UnsafeCell<T> as *mut T;
  unsafe { &mut *t }
}
```

```rust
# use std::cell::UnsafeCell;
fn get_shared<T>(ptr: &mut T) -> &UnsafeCell<T> {
  let t = ptr as *mut T as *const UnsafeCell<T>;
  // SAFETY: `T` and `UnsafeCell<T>` have the same memory layout
  unsafe { &*t }
}
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2311).
