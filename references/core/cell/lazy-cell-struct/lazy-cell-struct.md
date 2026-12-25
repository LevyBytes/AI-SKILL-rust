# `std::cell::LazyCell` struct and how it relates to `OnceCell`

## `std::cell::LazyCell` struct

```rust
pub struct LazyCell<T, F = fn() -> T> { /* private fields */ }
```

`std::cell::LazyCell`, also `core::cell::LazyCell`.

Stable since 1.80.0.

A value which is initialized on the first access.

For a thread-safe version of this struct, see [`std::sync::LazyLock`](../../../std/sync/lazy-lock-struct/lazy-lock-struct.md).

### Poisoning

If the initialization closure passed to [`LazyCell::new`](new-default-and-from.md#new) panics, the cell will be poisoned.
Once the cell is poisoned, any threads that attempt to access this cell (via a dereference
or via an explicit call to [`force()`](force-and-force-mut.md#force)) will panic.

This concept is similar to that of poisoning in the [`std::sync::poison`](../../../std/sync/poison/poison-module.md) module. A key
difference, however, is that poisoning in `LazyCell` is _unrecoverable_. All future accesses of
the cell from other threads will panic, whereas a type in [`std::sync::poison`](../../../std/sync/poison/poison-module.md) like
[`std::sync::poison::Mutex`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) allows recovery via [`PoisonError::into_inner()`](../../../std/sync/poison/poison-error-struct/into-inner-get-ref-and-get-mut.md#into_inner).

### Examples

```rust
use std::cell::LazyCell;

let lazy: LazyCell<i32> = LazyCell::new(|| {
    println!("initializing");
    92
});
println!("ready");
println!("{}", *lazy);
println!("{}", *lazy);

// Prints:
//   ready
//   initializing
//   92
//   92
```

### Trait implementations

```rust
impl<T, F: FnOnce() -> T> Deref for LazyCell<T, F>
impl<T, F: FnOnce() -> T> DerefMut for LazyCell<T, F>
impl<T: Default> Default for LazyCell<T>
impl<T: Debug, F> Debug for LazyCell<T, F>
impl<T, F> From<T> for LazyCell<T, F>
```

## `LazyCell<T, F>`

A common pattern with OnceCell is, for a given OnceCell, to use the same function on every
call to [`OnceCell::get_or_init`](../once-cell-struct/get-or-init-and-get-mut-or-init.md#get_or_init) with that cell. This is what is offered by `LazyCell`,
which pairs cells of `T` with functions of `F`, and always calls `F` before it yields `&T`.
This happens implicitly by simply attempting to dereference the LazyCell to get its contents,
so its use is much more transparent with a place which has been initialized by a constant.

More complicated patterns that don't fit this description can be built on `OnceCell<T>` instead.

`LazyCell` works by providing an implementation of `impl Deref` that calls the function,
so you can just use it by dereference (e.g. `*lazy_cell` or `lazy_cell.deref()`).

The corresponding [`Sync`](../../marker/sync-trait.md) version of `LazyCell<T, F>` is [`LazyLock<T, F>`](../../../std/sync/lazy-lock-struct/lazy-lock-struct.md).

Source: [`lazy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/lazy.rs#L54), [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs).
