# Implementing Arc and Mutex

Knowing the theory is all fine and good, but the *best* way to understand
something is to use it. To better understand atomics and interior mutability,
we'll be implementing versions of the standard library's `Arc` and `Mutex` types.

TODO: Write `Mutex` chapters.

- Open when choosing `NonNull<ArcInner<T>>`, `PhantomData` and an atomic count as fields. [Implementing Arc: Layout](layout.md).
- Open when writing `new`, which starts the count at 1. [Base Code: Constructing the Arc](constructing-the-arc.md).
- Open when asking why both traits require `T: Sync + Send`. [Base Code: Send and Sync for `Arc`](send-and-sync.md).
- Open when turning the inner pointer into `&T`. [Base Code: Getting the `ArcInner` and Deref](deref.md).
- Open when wanting the state of the example before cloning is added. [Base Code: the struct, `new`, `Send`, `Sync` and `Deref` together](base-code-together.md).
- Open when asking why `Relaxed` is enough for `fetch_add`. [Cloning: incrementing the reference count of `Arc`](incrementing-the-reference-count-of-arc.md).
- Open when leaked clones could wrap the counter, so the program aborts past `isize::MAX`. [Guarding against reference count overflow](guarding-against-reference-count-overflow.md).
- Open when choosing `Release` for `fetch_sub` and an `Acquire` fence before the last drop. [Dropping: Decrementing the count and memory ordering](decrementing-the-count-and-memory-ordering.md).
- Open when the last owner turns the pointer back into a `Box`. [Freeing the data behind an `Arc`](freeing-the-data-behind-an-arc.md).
- Open when wanting the complete reference-counted pointer in one file. [Final Code of `Arc`](final-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`arc-and-mutex`](https://doc.rust-lang.org/1.100.1/nomicon/arc-mutex/arc-and-mutex.html).
