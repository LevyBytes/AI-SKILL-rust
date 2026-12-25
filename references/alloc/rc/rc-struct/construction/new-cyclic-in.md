# `Rc`: `new_cyclic_in`

```rust
pub fn new_cyclic_in<F>(data_fn: F, alloc: A) -> Rc<T, A>
where
    F: FnOnce(&Weak<T, A>) -> T,
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Rc<T, A>` in the given allocator while giving you a `Weak<T, A>` to the allocation,
to allow you to construct a `T` which holds a weak pointer to itself.

Generally, a structure circularly referencing itself, either directly or
indirectly, should not hold a strong reference to itself to prevent a memory leak.
Using this function, you get access to the weak pointer during the
initialization of `T`, before the `Rc<T, A>` is created, such that you can
clone and store it inside the `T`.

`new_cyclic_in` first allocates the managed allocation for the `Rc<T, A>`,
then calls your closure, giving it a `Weak<T, A>` to this allocation,
and only afterwards completes the construction of the `Rc<T, A>` by placing
the `T` returned from your closure into the allocation.

Since the new `Rc<T, A>` is not fully-constructed until `Rc<T, A>::new_cyclic_in`
returns, calling [`upgrade`](../../weak-struct/upgrade.md) on the weak reference inside your closure will
fail and result in a `None` value.

## Panics

If `data_fn` panics, the panic is propagated to the caller, and the
temporary [`Weak<T, A>`](../../weak-struct/weak-struct.md) is dropped normally.

## Examples

See [`new_cyclic`](new-cyclic.md).

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L797).
