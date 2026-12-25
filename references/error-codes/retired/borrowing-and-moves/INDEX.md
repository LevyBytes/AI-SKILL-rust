# Retired error codes: borrowing, moves and mutation

- Open when older compiler output shows E0504 for a `move` closure that takes a variable while a reference to it lives. [Retired error code E0504: a borrowed variable moved into a closure](e0504.md).
- Open when older compiler output shows E0504 and the value must be borrowed first and moved later, or shared with a thread. [Retired error code E0504: scoped borrows and `Arc`](e0504-scoped-borrows-and-arc.md).
- Open when older compiler output shows E0383 for assigning one field of a struct after `drop`. [Retired error code E0383: partial reinitialization of a moved struct](e0383.md).
- Open when older compiler output shows E0386 for writing through a `&mut` kept in an immutable `Box`. [Retired error code E0386: mutation behind an immutable container](e0386.md).
- Open when older compiler output shows E0387 for a `Fn` closure that changes a captured variable. [Retired error code E0387: mutation of data a closure captured immutably](e0387.md).
- Open when older compiler output shows E0389 for writing through `&(&mut T)`. [Retired error code E0389: mutation through a shared reference](e0389.md).
- Open when older compiler output shows E0595 for a closure that changes a variable declared without `mut`. [Retired error code E0595: a closure that mutates an immutable variable](e0595.md).
- Open when older compiler output shows E0729 for the warning that non-lexical lifetimes will reject the code. [Retired error code E0729: code the old borrow checker wrongly accepted](e0729.md).
- Open when older compiler output shows E0796 for `&mut X` where `X` is a `static mut`. [Retired error code E0796: a reference to a mutable static](e0796.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
