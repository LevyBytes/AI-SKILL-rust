# `std::cell::RefCell` struct and its methods

- Open when a value behind `&` must be mutated and the borrow rules should be checked while the program runs. [`std::cell::RefCell` struct](ref-cell-struct.md).
- Open when wrapping a value whose borrows should be checked at run time. [`RefCell`: creating with `new`, `Default` and `From`](new-default-and-from.md).
- Open when the wrapper is no longer needed and its contents are wanted by ownership. [`RefCell`: `into_inner`](into-inner.md).
- Open when the old contents must be moved out while a new, computed or default value goes in. [`RefCell`: `replace`, `replace_with` and `take`](replace-replace-with-and-take.md).
- Open when the contents of two cells change places, and an active borrow or the same cell twice would panic. [`RefCell`: `swap`](swap.md).
- Open when code reads the contents and an active mutable borrow should panic or be reported as an error. [`RefCell`: shared access with `borrow` and `try_borrow`, and `BorrowError`](borrow-and-try-borrow.md).
- Open when code changes the contents, or a second borrow panics. [`RefCell`: exclusive access with `borrow_mut` and `try_borrow_mut`, and `BorrowMutError`](borrow-mut-and-try-borrow-mut.md).
- Open when unsafe code needs a `*mut T` to the contents without touching the borrow counter. [`RefCell`: `as_ptr`](as-ptr.md).
- Open when the cell itself is held by `&mut`, so no run-time borrow check is needed. [`RefCell`: `get_mut`](get-mut.md).
- Open when a leaked `Ref` or `RefMut` guard left the cell permanently borrowed. [`RefCell`: `undo_leak`](undo-leak.md).
- Open when unsafe code wants a plain `&T` without a guard that tracks the borrow. [`RefCell`: `try_borrow_unguarded`](try-borrow-unguarded.md).
- Open when cloning a struct that holds the cell, which panics during an active mutable borrow. [`RefCell`: `Clone` implementation](clone.md).
- Open when two cells are compared or sorted and an active mutable borrow would panic. [`RefCell`: comparing with `PartialEq`, `PartialOrd` and `Ord`](comparison-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
