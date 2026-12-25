# `std::ptr::from_mut` function

```rust
#[must_use]
pub const fn from_mut<T: PointeeSized>(r: &mut T) -> *mut T
```

`std::ptr::from_mut`, also `core::ptr::from_mut`. Stable since 1.76.0; const since 1.76.0.

Converts a mutable reference to a raw pointer.

For `r: &mut T`, `from_mut(r)` is equivalent to `r as *mut T` (except for the caveat noted
below), but is a bit safer since it will never silently change type or mutability, in particular
if the code is refactored.

The caller must ensure that the pointee outlives the pointer this function returns, or else it
will end up dangling.

## Interaction with lifetime extension

Note that this has subtle interactions with the rules for lifetime extension of temporaries in
tail expressions. This code is valid, albeit in a non-obvious way:

```rust
# type T = i32;
# fn foo() -> T { 42 }
// The temporary holding the return value of `foo` has its lifetime extended,
// because the surrounding expression involves no function call.
let p = &mut foo() as *mut T;
unsafe { p.write(T::default()) };
```

Naively replacing the cast with `from_mut` is not valid:

```rust,no_run
# use std::ptr;
# type T = i32;
# fn foo() -> T { 42 }
// The temporary holding the return value of `foo` does *not* have its lifetime extended,
// because the surrounding expression involves a function call.
let p = ptr::from_mut(&mut foo());
unsafe { p.write(T::default()) }; // UB! Writing to a dangling pointer ⚠️
```

The recommended way to write this code is to avoid relying on lifetime extension
when raw pointers are involved:

```rust
# use std::ptr;
# type T = i32;
# fn foo() -> T { 42 }
let mut x = foo();
let p = ptr::from_mut(&mut x);
unsafe { p.write(T::default()) };
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L1175).
