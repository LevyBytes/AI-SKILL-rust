# `UnsafeCell`: `as_ref_unchecked` and `as_mut_unchecked`

## `as_ref_unchecked`

```rust
pub const unsafe fn as_ref_unchecked(&self) -> &T
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.100.0; const since 1.100.0.

Get a shared reference to the value within the `UnsafeCell`.

### Safety

- It is Undefined Behavior to call this while any mutable
  reference to the wrapped value is alive.
- Mutating the wrapped value while the returned
  reference is alive is Undefined Behavior.

### Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let val = unsafe { uc.as_ref_unchecked() };
assert_eq!(val, &5);
```

## `as_mut_unchecked`

```rust
pub const unsafe fn as_mut_unchecked(&self) -> &mut T
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.100.0; const since 1.100.0.

Get an exclusive reference to the value within the `UnsafeCell`.

### Safety

- It is Undefined Behavior to call this while any other
  reference(s) to the wrapped value are alive.
- Mutating the wrapped value through other means while the
  returned reference is alive is Undefined Behavior.

### Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

unsafe { *uc.as_mut_unchecked() += 1; }
assert_eq!(uc.into_inner(), 6);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2524).
