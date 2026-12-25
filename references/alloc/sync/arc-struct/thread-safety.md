# `Arc`: thread safety and the choice between `Arc` and `Rc`

## Thread Safety

Unlike [`Rc<T>`](../../rc/rc-struct/rc-struct.md), `Arc<T>` uses atomic operations for its reference
counting. This means that it is thread-safe. The disadvantage is that
atomic operations are more expensive than ordinary memory accesses. If you
are not sharing reference-counted allocations between threads, consider using
[`Rc<T>`](../../rc/rc-struct/rc-struct.md) for lower overhead. [`Rc<T>`](../../rc/rc-struct/rc-struct.md) is a safe default, because the
compiler will catch any attempt to send an [`Rc<T>`](../../rc/rc-struct/rc-struct.md) between threads.
However, a library might choose `Arc<T>` in order to give library consumers
more flexibility.

`Arc<T>` will implement [`Send`](../../../core/marker/send-trait.md) and [`Sync`](../../../core/marker/sync-trait.md) as long as the `T` implements
[`Send`](../../../core/marker/send-trait.md) and [`Sync`](../../../core/marker/sync-trait.md). Why can't you put a non-thread-safe type `T` in an
`Arc<T>` to make it thread-safe? This may be a bit counter-intuitive at
first: after all, isn't the point of `Arc<T>` thread safety? The key is
this: `Arc<T>` makes it thread safe to have multiple ownership of the same
data, but it  doesn't add thread safety to its data. Consider
[`Arc<RefCell<T>>`](../../../core/cell/ref-cell-struct/ref-cell-struct.md). [`RefCell<T>`](../../../core/cell/ref-cell-struct/ref-cell-struct.md) isn't [`Sync`](../../../core/marker/sync-trait.md), and if `Arc<T>` was always
[`Send`](../../../core/marker/send-trait.md), [`Arc<RefCell<T>>`](../../../core/cell/ref-cell-struct/ref-cell-struct.md) would be as well. But then we'd have a problem:
[`RefCell<T>`](../../../core/cell/ref-cell-struct/ref-cell-struct.md) is not thread safe; it keeps track of the borrowing count using
non-atomic operations.

In the end, this means that you may need to pair `Arc<T>` with some sort of
[`std::sync`](../../../std/sync/the-need-for-synchronization.md) type, usually [`Mutex<T>`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md).

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L274).
