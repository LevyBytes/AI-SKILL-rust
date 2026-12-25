# `pointer`: `read` and `read_unaligned`

## `read` for `*const T`

```rust
pub const unsafe fn read(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.71.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

See [`ptr::read`](../../../ptr/read-function.md) for safety concerns and examples.

## `read` for `*mut T`

```rust
pub const unsafe fn read(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.71.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

See [`ptr::read`](../../../ptr/read-function.md) for safety concerns and examples.

## `read_unaligned` for `*const T`

```rust
pub const unsafe fn read_unaligned(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.26.0; const since 1.71.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

Unlike `read`, the pointer may be unaligned.

See [`ptr::read_unaligned`](../../../ptr/read-unaligned-function.md) for safety concerns and examples.

## `read_unaligned` for `*mut T`

```rust
pub const unsafe fn read_unaligned(self) -> T
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.26.0; const since 1.71.0.

Reads the value from `self` without moving it. This leaves the
memory in `self` unchanged.

Unlike `read`, the pointer may be unaligned.

See [`ptr::read_unaligned`](../../../ptr/read-unaligned-function.md) for safety concerns and examples.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1149), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
