# `std::sync`: blocking guarantees

## Blocking guarantees

Methods that are documented not to block will never block for an unbounded length of time.
That is, they may internally block through platform primitives but still "behave" like they are non-blocking. This difference is invisible to most programs.

This is only of note to platforms which disallow blocking, such as multithreaded WebAssembly on the main thread.
None of the implementations in `std::sync` are guaranteed to be (or remain) non-blocking in this regard.

Source: [`sync`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mod.rs).
