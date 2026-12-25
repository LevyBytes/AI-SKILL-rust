# `MaybeUninit`: `assume_init_drop`

```rust
pub unsafe fn assume_init_drop(&mut self)
```

`impl<T> MaybeUninit<T>`. Stable since 1.60.0; const is nightly-only: `const_drop_in_place`.

Drops the contained value in place.

If you have ownership of the `MaybeUninit`, you can also use
[`assume_init`](assume-init.md) as an alternative.

## Safety

It is up to the caller to guarantee that the `MaybeUninit<T>` really is
in an initialized state. Calling this when the content is not yet fully
initialized causes undefined behavior.

On top of that, all additional invariants of the type `T` must be
satisfied, as the `Drop` implementation of `T` (or its members) may
rely on this. For example, setting a `Vec<T>` to an invalid but
non-null address makes it initialized (under the current implementation;
this does not constitute a stable guarantee), because the only
requirement the compiler knows about it is that the data pointer must be
non-null. Dropping such a `Vec<T>` however will cause undefined
behavior.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L826).
