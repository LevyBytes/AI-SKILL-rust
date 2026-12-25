# `pointer`: `PartialEq`, `Eq`, `PartialOrd` and `Ord`

## `PartialEq` for `*const T`

```rust
impl<T: PointeeSized> PartialEq for *const T
```

Stable since 1.0.0.

Pointer equality is by address, as produced by the [`<*const T>::addr`](../address-and-alignment/addr.md) method.

## `PartialEq` for `*mut T`

```rust
impl<T: PointeeSized> PartialEq for *mut T
```

Stable since 1.0.0.

Pointer equality is by address, as produced by the [`<*mut T>::addr`](../address-and-alignment/addr.md) method.

## `Eq` for `*const T`

```rust
impl<T: PointeeSized> Eq for *const T
```

Stable since 1.0.0.

Pointer equality is an equivalence relation.

## `Eq` for `*mut T`

```rust
impl<T: PointeeSized> Eq for *mut T
```

Stable since 1.0.0.

Pointer equality is an equivalence relation.

## `Ord` for `*const T`

```rust
impl<T: PointeeSized> Ord for *const T
```

Stable since 1.0.0.

Pointer comparison is by address, as produced by the [`<*const T>::addr`](../address-and-alignment/addr.md) method.

## `Ord` for `*mut T`

```rust
impl<T: PointeeSized> Ord for *mut T
```

Stable since 1.0.0.

Pointer comparison is by address, as produced by the [`<*mut T>::addr`](../address-and-alignment/addr.md) method.

## `PartialOrd` for `*const T`

```rust
impl<T: PointeeSized> PartialOrd for *const T
```

Stable since 1.0.0.

Pointer comparison is by address, as produced by the [`<*const T>::addr`](../address-and-alignment/addr.md) method.

## `PartialOrd` for `*mut T`

```rust
impl<T: PointeeSized> PartialOrd for *mut T
```

Stable since 1.0.0.

Pointer comparison is by address, as produced by the [`<*mut T>::addr`](../address-and-alignment/addr.md) method.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1596), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
