# `std` crate: use before and after `main()`

## Use before and after `main()`

Many parts of the standard library are expected to work before and after `main()`;
but this is not guaranteed or ensured by tests. It is recommended that you write your own tests
and run them on each platform you wish to support.
This means that use of `std` before/after main, especially of features that interact with the
OS or global state, is exempted from stability and portability guarantees and instead only
provided on a best-effort basis. Nevertheless bug reports are appreciated.

On the other hand `core` and `alloc` are most likely to work in such environments with
the caveat that any hookable behavior such as panics, oom handling or allocators will also
depend on the compatibility of the hooks.

Some features may also behave differently outside main, e.g. stdio could become unbuffered,
some panics might turn into aborts, backtraces might not get symbolicated or similar.

Non-exhaustive list of known limitations:

- after-main use of thread-locals, which also affects additional features:
  - [`thread::current()`](thread/current-and-current-id.md#current)
- under UNIX, before main, file descriptors 0, 1, and 2 may be unchanged
  (they are guaranteed to be open during main,
   and are opened to /dev/null O_RDWR if they weren't open on program start)

Source: [`std`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/lib.rs).
