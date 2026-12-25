# Panicking step 2: `panic_abort` and `panic_unwind`

## Step 2: The panic runtime

Rust provides two panic runtimes: `panic_abort` and `panic_unwind`.
The user chooses between them at build time via their `Cargo.toml`

`panic_abort` is extremely simple: its implementation of `__rust_start_panic` just aborts,
as you would expect.

`panic_unwind` is the more interesting case.

In its implementation of `__rust_start_panic`, we take the `usize`, convert
it back to a `*mut &mut dyn PanicPayload`, dereference it, and call `take_box`
on the `&mut dyn PanicPayload`.
At this point, we have a raw pointer to the payload
itself (a `*mut (dyn Send + Any)`): that is, a raw pointer to the actual value
provided by the user who called `panic!`.

At this point, the platform-independent code ends.
We now call into platform-specific unwinding logic (e.g `unwind`).
This code is responsible for unwinding the stack, running any 'landing pads' associated
with each frame (currently, running destructors), and transferring control
to the `catch_unwind` frame.

Note that all panics either abort the process or get caught by some call to `catch_unwind`.
In particular, in std's [runtime service](https://github.com/rust-lang/rust/blob/HEAD/library/std/src/rt.rs),
the call to the user-provided `main` function is wrapped in `catch_unwind`.

Source: [`panic-implementation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/panic-implementation.md#step-2-the-panic-runtime).
