# `must_use`: marking the result of an error macro

## Example

```rust
#![feature(hint_must_use)]

use core::fmt;

pub struct Error(/* ... */);

#[macro_export]
macro_rules! make_error {
    ($($args:expr),*) => {
        core::hint::must_use({
            let error = make_error(core::format_args!($($args),*));
            error
        })
    };
}

// Implementation detail of make_error! macro.
#[doc(hidden)]
pub fn make_error(args: fmt::Arguments<'_>) -> Error {
    Error(/* ... */)
}

fn demo() -> Option<Error> {
    if true {
        // Oops, meant to write `return Some(make_error!("..."));`
        Some(make_error!("..."));
    }
    None
}
#
# // Make rustdoc not wrap the whole snippet in fn main, so that $crate::make_error works
# fn main() {}
```

In the above example, we'd like an `unused_must_use` lint to apply to the
value created by `make_error!`. However, neither `#[must_use]` on a struct
nor `#[must_use]` on a function is appropriate here, so the macro expands
using `core::hint::must_use` instead.

Source: [`hint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hint.rs#L613).
