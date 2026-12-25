# `try_as_dyn`: examples

## Examples

Using `try_as_dyn` to use bytewise comparison instead of PartialEq for certain types, similar to
the standard library's optimization for slices:

The full example is in [try-as-dyn-examples-example.rs](../../../assets/core/try-as-dyn-examples-example.rs), 51 lines.

Using `try_as_dyn` for debugging:

```rust
#![feature(try_as_dyn)]

use core::any::{try_as_dyn, type_name};
use core::fmt::Debug;

/// Prints a value of type T, attempting to use its Debug implementation with try_as_dyn.
fn debug_println<T: ?Sized>(x: &T) {
    if let Some(debug) = try_as_dyn::<T, dyn Debug>(x) {
        println!("{:?}", debug);
    } else {
        // T does not implement Debug, or try_as_dyn returned a false negative.
        // Print the name of the type instead.
        //
        // We're not relying on this for correctness; it's just for debugging,
        // so we can tolerate false negatives.
        println!("<{}>", type_name::<T>());
    }
}

/// This type does not implement Debug.
struct NoDebug;

// Prints "Hello, world!" unless try_as_dyn returns a false negative.
debug_println(&"Hello, world!");

// Prints the name of the type, since it does not have a Debug implementation.
debug_println(&NoDebug);

// The current implementation of try_as_dyn gives a false positive in this case!
debug_println(&"Hello, world!" as &dyn Debug);
```

Source: [`any.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/any.rs#L1153).
