# `pointer`: `read_volatile` and `write_volatile`

## `read_volatile` for `*const T`

```rust
pub unsafe fn read_volatile(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const is nightly-only: `const_volatile`.

Performs a volatile read of the value from `self` without moving it. This
leaves the memory in `self` unchanged.

[Volatile operations are not elided or reordered](../../../ptr/non-null-struct/read-methods.md#read_volatile).

See [`ptr::read_volatile`](../../../ptr/read-volatile-function.md) for safety concerns and examples.

## `read_volatile` for `*mut T`

```rust
pub unsafe fn read_volatile(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const is nightly-only: `const_volatile`.

Performs a volatile read of the value from `self` without moving it. This
leaves the memory in `self` unchanged.

[Volatile operations are not elided or reordered](../../../ptr/non-null-struct/read-methods.md#read_volatile).

See [`ptr::read_volatile`](../../../ptr/read-volatile-function.md) for safety concerns and examples.

## `write_volatile`

```rust
pub unsafe fn write_volatile(self, val: T)
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const is nightly-only: `const_volatile`.

Performs a volatile write of a memory location with the given value without
reading or dropping the old value.

[Volatile operations are not elided or reordered](../../../ptr/non-null-struct/read-methods.md#read_volatile).

See [`ptr::write_volatile`](../../../ptr/write-volatile-function.md) for safety concerns and examples.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1171), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
