# `Mutex`: `Send` and `Sync`

## `Send` for `Mutex<T>`

```rust
impl<T: ?Sized + Send> Send for Mutex<T>
```

Stable since 1.0.0.

`T` must be `Send` for a [`Mutex`](mutex-struct-and-examples.md) to be `Send` because it is possible to acquire
the owned `T` from the `Mutex` via [`into_inner`](into-inner-get-mut-and-data-ptr.md#into_inner).

## `Sync` for `Mutex<T>`

```rust
impl<T: ?Sized + Send> Sync for Mutex<T>
```

Stable since 1.0.0.

`T` must be `Send` for [`Mutex`](mutex-struct-and-examples.md) to be `Sync`.
This ensures that the protected data can be accessed safely from multiple threads
without causing data races or other unsafe behavior.

[`Mutex<T>`](mutex-struct-and-examples.md) provides mutable access to `T` to one thread at a time. However, it's essential
for `T` to be `Send` because it's not safe for non-`Send` structures to be accessed in
this manner. For instance, consider [`Rc`](../../../../alloc/rc/rc-struct/rc-struct.md), a non-atomic reference counted smart pointer,
which is not `Send`. With `Rc`, we can have multiple copies pointing to the same heap
allocation with a non-atomic reference count. If we were to use `Mutex<Rc<_>>`, it would
only protect one instance of `Rc` from shared access, leaving other copies vulnerable
to potential data races.

Also note that it is not necessary for `T` to be `Sync` as `&T` is only made available
to one thread at a time if `T` is not `Sync`.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L238).
