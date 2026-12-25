# `std::thread::LocalKey`: thread-local storage, initialization, destruction and shared access

```rust
pub struct LocalKey<T: 'static> { /* private fields */ }
```

`std::thread::LocalKey`.

Stable since 1.0.0.

A thread local storage (TLS) key which owns its contents.

This key uses the fastest implementation available on the target platform.
It is instantiated with the [`thread_local!`](../../macros/thread-local-macro.md) macro and the
primary method is the [`with`](with-and-try-with.md#with) method, though there are helpers to make
working with [`Cell`](../../../core/cell/cell-struct/cell-struct.md) types easier.

The [`with`](with-and-try-with.md#with) method yields a reference to the contained value which cannot
outlive the current thread or escape the given closure.

## Thread-local storage

This module also provides an implementation of thread-local storage for Rust
programs. Thread-local storage is a method of storing data into a global
variable that each thread in the program will have its own copy of.
Threads do not share this data, so accesses do not need to be synchronized.

A thread-local key owns the value it contains and will destroy the value when the
thread exits. It is created with the [`thread_local!`](../../macros/thread-local-macro.md) macro and can contain any
value that is `'static` (no borrowed pointers). It provides an accessor function,
[`with`](with-and-try-with.md#with), that yields a shared reference to the value to the specified
closure. Thread-local keys allow only shared access to values, as there would be no
way to guarantee uniqueness if mutable borrows were allowed. Most values
will want to make use of some form of **interior mutability** through the
[`Cell`](../../../core/cell/cell-struct/cell-struct.md) or [`RefCell`](../../../core/cell/ref-cell-struct/ref-cell-struct.md) types.

## Initialization and Destruction

Initialization is dynamically performed on the first call to a setter (e.g.
[`with`](with-and-try-with.md#with)) within a thread, and values that implement [`Drop`](../../../core/ops/drop-trait/drop-trait.md) get
destructed when a thread exits. Some platform-specific caveats apply, which
are explained below.
Note that, should the destructor panic, the whole process will be [aborted](../../process/abort-function.md).
On platforms where initialization requires memory allocation, this is
performed directly through [`System`](../../alloc/system-struct.md), allowing the [global allocator](../../alloc/alloc-module.md)
to make use of thread local storage.

A `LocalKey`'s initializer cannot recursively depend on itself. Using a
`LocalKey` in this way may cause panics, aborts, or infinite recursion on
the first call to `with`.

## Single-thread Synchronization

Though there is no potential race with other threads, it is still possible to
obtain multiple references to the thread-local data in different places on
the call stack. For this reason, only shared (`&T`) references may be obtained.

To allow obtaining an exclusive mutable reference (`&mut T`), typically a
[`Cell`](../../../core/cell/cell-struct/cell-struct.md) or [`RefCell`](../../../core/cell/ref-cell-struct/ref-cell-struct.md) is used (see the [`std::cell`](../../../core/cell/cell-module.md) for more information
on how exactly this works). To make this easier there are specialized
implementations for `LocalKey<Cell<T>>` and `LocalKey<RefCell<T>>`.

## Every implemented trait

```rust
impl<T: 'static> Debug for LocalKey<T>
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L115), [`thread`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/mod.rs).
