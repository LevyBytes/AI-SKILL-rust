# `[MaybeUninit<T>]`: `assume_init_ref`, `assume_init_mut` and `assume_init_drop`

## `assume_init_drop`

```rust
pub unsafe fn assume_init_drop(&mut self)
```

`impl<T> [MaybeUninit<T>]`. Stable since 1.93.0; const is nightly-only: `const_drop_in_place`.

Drops the contained values in place.

### Safety

It is up to the caller to guarantee that every `MaybeUninit<T>` in the slice
really is in an initialized state. Calling this when the content is not yet
fully initialized causes undefined behavior.

On top of that, all additional invariants of the type `T` must be
satisfied, as the `Drop` implementation of `T` (or its members) may
rely on this. For example, setting a `Vec<T>` to an invalid but
non-null address makes it initialized (under the current implementation;
this does not constitute a stable guarantee), because the only
requirement the compiler knows about it is that the data pointer must be
non-null. Dropping such a `Vec<T>` however will cause undefined
behaviour.

## `assume_init_ref`

```rust
pub const unsafe fn assume_init_ref(&self) -> &[T]
```

`impl<T> [MaybeUninit<T>]`. Stable since 1.93.0; const since 1.93.0.

Gets a shared reference to the contained value.

### Safety

Calling this when the content is not yet fully initialized causes undefined
behavior: it is up to the caller to guarantee that every `MaybeUninit<T>` in
the slice really is in an initialized state.

## `assume_init_mut`

```rust
pub const unsafe fn assume_init_mut(&mut self) -> &mut [T]
```

`impl<T> [MaybeUninit<T>]`. Stable since 1.93.0; const since 1.93.0.

Gets a mutable (unique) reference to the contained value.

### Safety

Calling this when the content is not yet fully initialized causes undefined
behavior: it is up to the caller to guarantee that every `MaybeUninit<T>` in the
slice really is in an initialized state. For instance, `.assume_init_mut()` cannot
be used to initialize a `MaybeUninit` slice.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1554).
