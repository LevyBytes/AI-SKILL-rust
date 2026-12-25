# `become` keyword

Perform a tail-call of a function.

`feature(explicit_tail_calls)` is currently incomplete and may not work properly.

When tail calling a function, instead of its stack frame being added to the
stack, the stack frame of the caller is directly replaced with the callee's.
This means that as long as a loop in a call graph only uses tail calls, the
stack growth will be bounded.

This is useful for writing functional-style code (since it prevents recursion
from exhausting resources) or for code optimization (since a tail call
*might* be cheaper than a normal call, tail calls can be used in a similar
manner to computed goto).

Example of using `become` to implement functional-style `fold`:

```rust,ignore-wasm
#![feature(explicit_tail_calls)]
#![expect(incomplete_features)]

fn fold<T: Copy, S>(slice: &[T], init: S, f: impl Fn(S, T) -> S) -> S {
    match slice {
        // without `become`, on big inputs this could easily overflow the
        // stack. using a tail call guarantees that the stack will not grow unboundedly
        [first, rest @ ..] => become fold(rest, f(init, *first), f),
        [] => init,
    }
}
```

Compilers can already perform "tail call optimization" -- they can replace normal
calls with tail calls, although there are no guarantees that this will be done.
However, to perform TCO, the call needs to be the last thing that happens
in the functions and be returned from it. This requirement is often broken
by drop code for locals, which is run after computing the return expression:

```rust
fn example() {
    let string = "meow".to_owned();
    println!("{string}");
    return help(); // this is *not* the last thing that happens in `example`...
}

// ... because it is desugared to this:
fn example_desugared() {
    let string = "meow".to_owned();
    println!("{string}");
    let tmp = help();
    drop(string);
    return tmp;
}

fn help() {}
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1277).
