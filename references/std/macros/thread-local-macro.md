# `std::thread_local` macro

```rust
macro_rules! thread_local {
    () => { ... };
    ($($tt:tt)+) => { ... };
}
```

`std::thread_local`. Stable since 1.0.0.

Declare a new thread local storage key of type [`std::thread::LocalKey`](../thread/local-key-struct/local-key-struct.md).

## Syntax

The macro wraps any number of static declarations and makes them thread local.
Publicity and attributes for each static are allowed. Example:

```rust
use std::cell::{Cell, RefCell};

thread_local! {
    pub static FOO: Cell<u32> = const { Cell::new(1) };

    static BAR: RefCell<Vec<f32>> = RefCell::new(vec![1.0, 2.0]);
}

assert_eq!(FOO.get(), 1);
BAR.with_borrow(|v| assert_eq!(v[1], 2.0));
```

Note that only shared references (`&T`) to the inner data may be obtained, so a
type such as [`Cell`](../../core/cell/cell-struct/cell-struct.md) or [`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md) is typically used to allow mutating access.

This macro supports a special `const {}` syntax that can be used
when the initialization expression can be evaluated as a constant.
This can enable a more efficient thread local implementation that
can avoid lazy initialization. For types that do not
[need to be dropped](../../core/mem/needs-drop-function.md), this can enable an
even more efficient implementation that does not need to
track any additional state.

```rust
use std::cell::RefCell;

thread_local! {
    pub static FOO: RefCell<Vec<u32>> = const { RefCell::new(Vec::new()) };
}

FOO.with_borrow(|v| assert_eq!(v.len(), 0));
```

See [`LocalKey` documentation](../thread/local-key-struct/local-key-struct.md) for more
information.

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L349).
