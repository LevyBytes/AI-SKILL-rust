# `std::cell` module: choosing between `Cell`, `RefCell` and `OnceCell`

## `std::cell` module

Module `std::cell`, also `core::cell`.

Stable since 1.0.0.

Shareable mutable containers.

Rust memory safety is based on this rule: Given an object `T`, it is only possible to
have one of the following:

- Several immutable references (`&T`) to the object (also known as **aliasing**).
- One mutable reference (`&mut T`) to the object (also known as **mutability**).

This is enforced by the Rust compiler. However, there are situations where this rule is not
flexible enough. Sometimes it is required to have multiple references to an object and yet
mutate it.

Shareable mutable containers exist to permit mutability in a controlled manner, even in the
presence of aliasing. [`Cell<T>`](cell-struct/cell-struct.md), [`RefCell<T>`](ref-cell-struct/ref-cell-struct.md), and [`OnceCell<T>`](once-cell-struct/once-cell-struct.md) allow doing this in
a single-threaded way - they do not implement [`Sync`](../marker/sync-trait.md). (If you need to do aliasing and
mutation among multiple threads, [`Mutex<T>`](../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md), [`RwLock<T>`](../../std/sync/poison/rw-lock-struct/rw-lock-struct.md), [`OnceLock<T>`](../../std/sync/once-lock-struct/once-lock-struct.md) or [`atomic`](../sync/atomic/atomic-module.md)
types are the correct data structures to do so).

Values of the `Cell<T>`, `RefCell<T>`, and `OnceCell<T>` types may be mutated through shared
references (i.e. the common `&T` type), whereas most Rust types can only be mutated through
unique (`&mut T`) references. We say these cell types provide 'interior mutability'
(mutable via `&T`), in contrast with typical Rust types that exhibit 'inherited mutability'
(mutable only via `&mut T`).

Cell types come in four flavors: `Cell<T>`, `RefCell<T>`, `OnceCell<T>`, and `LazyCell<T>`.
Each provides a different way of providing safe interior mutability.

## `Cell<T>`

[`Cell<T>`](cell-struct/cell-struct.md) implements interior mutability by moving values in and out of the cell. That is, a
`&T` to the inner value can never be obtained, and the value itself cannot be directly
obtained without replacing it with something else. This type provides the following
methods:

 - For types that implement [`Copy`](../marker/copy-trait/copy-trait.md), the [`get`](cell-struct/get-set-and-update.md#get) method retrieves the current
   interior value by duplicating it.
 - For types that implement [`Default`](../default-trait/default-trait.md), the [`take`](cell-struct/replace-and-take.md#take) method replaces the current
   interior value with [`Default::default()`](../default-trait/implementing-default.md#default) and returns the replaced value.
 - All types have:
   - [`replace`](cell-struct/replace-and-take.md#replace): replaces the current interior value and returns the replaced
     value.
   - [`into_inner`](cell-struct/into-inner.md): this method consumes the `Cell<T>` and returns the
     interior value.
   - [`set`](cell-struct/get-set-and-update.md#set): this method replaces the interior value, dropping the replaced value.

`Cell<T>` is typically used for more simple types where copying or moving values isn't too
resource intensive (e.g. numbers), and should usually be preferred over other cell types when
possible. For larger and non-copy types, `RefCell` provides some advantages.

## `RefCell<T>`

[`RefCell<T>`](ref-cell-struct/ref-cell-struct.md) uses Rust's lifetimes to implement "dynamic borrowing", a process whereby one can
claim temporary, exclusive, mutable access to the inner value. Borrows for `RefCell<T>`s are
tracked at _runtime_, unlike Rust's native reference types which are entirely tracked
statically, at compile time.

An immutable reference to a `RefCell`'s inner value (`&T`) can be obtained with
[`borrow`](ref-cell-struct/borrow-and-try-borrow.md#borrow), and a mutable borrow (`&mut T`) can be obtained with
[`borrow_mut`](ref-cell-struct/borrow-mut-and-try-borrow-mut.md#borrow_mut). When these functions are called, they first verify that
Rust's borrow rules will be satisfied: any number of immutable borrows are allowed or a
single mutable borrow is allowed, but never both. If a borrow is attempted that would violate
these rules, the thread will panic.

The corresponding [`Sync`](../marker/sync-trait.md) version of `RefCell<T>` is [`RwLock<T>`](../../std/sync/poison/rw-lock-struct/rw-lock-struct.md).

## `OnceCell<T>`

[`OnceCell<T>`](once-cell-struct/once-cell-struct.md) is somewhat of a hybrid of `Cell` and `RefCell` that works for values that
typically only need to be set once. This means that a reference `&T` can be obtained without
moving or copying the inner value (unlike `Cell`) but also without runtime checks (unlike
`RefCell`). However, once set, its value cannot be updated unless you have a mutable
reference to the `OnceCell`.

`OnceCell` provides the following methods:

- [`get`](once-cell-struct/get-and-get-mut.md#get): obtain a reference to the inner value
- [`set`](once-cell-struct/set-and-try-insert.md#set): set the inner value if it is unset (returns a `Result`)
- [`get_or_init`](once-cell-struct/get-or-init-and-get-mut-or-init.md#get_or_init): return the inner value, initializing it if needed
- [`get_mut`](once-cell-struct/get-and-get-mut.md#get_mut): provide a mutable reference to the inner value, only available
  if you have a mutable reference to the cell itself.

The corresponding [`Sync`](../marker/sync-trait.md) version of `OnceCell<T>` is [`OnceLock<T>`](../../std/sync/once-lock-struct/once-lock-struct.md).

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs).
