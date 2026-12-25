# `std::boxed::ThinBox` struct

`std::boxed::ThinBox`, also `alloc::boxed::ThinBox`.

```rust
pub struct ThinBox<T: ?Sized> { /* private fields */ }
```

Nightly-only: `thin_box`.

ThinBox.

A thin pointer for heap allocation, regardless of T.

## Examples

```rust
#![feature(thin_box)]
use std::boxed::ThinBox;

let five = ThinBox::new(5);
let thin_slice = ThinBox::<[i32]>::new_unsize([1, 2, 3, 4]);

let size_of_ptr = size_of::<*const ()>();
assert_eq!(size_of_ptr, size_of_val(&five));
assert_eq!(size_of_ptr, size_of_val(&thin_slice));
```

## Trait implementations

```rust
impl<T: ?Sized + Send> Send for ThinBox<T>
impl<T: ?Sized + Sync> Sync for ThinBox<T>
impl<T: ?Sized + Debug> Debug for ThinBox<T>
impl<T: ?Sized + Display> Display for ThinBox<T>
impl<T: ?Sized> Deref for ThinBox<T>
impl<T: ?Sized> DerefMut for ThinBox<T>
impl<T: ?Sized> Drop for ThinBox<T>
impl<T: ?Sized + Error> Error for ThinBox<T>
impl<T> From<T> for ThinBox<T>
```

Source: [`thin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/thin.rs#L38).
