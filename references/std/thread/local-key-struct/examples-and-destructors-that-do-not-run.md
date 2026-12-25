# `std::thread::LocalKey`: example and when destructors do not run

## Examples

```rust
use std::cell::Cell;
use std::thread;

// explicit `const {}` block enables more efficient initialization
thread_local!(static FOO: Cell<u32> = const { Cell::new(1) });

assert_eq!(FOO.get(), 1);
FOO.set(2);

// each thread starts out with the initial value of 1
let t = thread::spawn(move || {
    assert_eq!(FOO.get(), 1);
    FOO.set(3);
});

// wait for the thread to complete and bail out on panic
t.join().unwrap();

// we retain our original value of 2 despite the child thread
assert_eq!(FOO.get(), 2);
```

## Platform-specific behavior

Note that a "best effort" is made to ensure that destructors for types
stored in thread local storage are run, but not all platforms can guarantee
that destructors will be run for all types in thread local storage. For
example, there are a number of known caveats where destructors are not run:

1. On Unix systems when pthread-based TLS is being used, destructors will
   not be run for TLS values on the main thread when it exits. Note that the
   application will exit immediately after the main thread exits as well.
2. On all platforms it's possible for TLS to re-initialize other TLS slots
   during destruction. Some platforms ensure that this cannot happen
   infinitely by preventing re-initialization of any slot that has been
   destroyed, but not all platforms have this guard. Those platforms that do
   not guard typically have a synthetic limit after which point no more
   destructors are run.
3. When the process exits on Windows systems, TLS destructors may only be
   run on the thread that causes the process to exit. This is because the
   other threads may be forcibly terminated.

   TLS destructors may be leaked if a thread exits while [converted into a fiber](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-convertthreadtofiber),
   or if Rust TLS destructor support is first needed while running in a fiber.

   If a process loads a Rust `cdylib`, it must not cause the Rust TLS destructor support
   to be initialized for the first time during process shutdown.

   When dynamically unloading a Rust `cdylib`, pending TLS destructors may run
   during the unload or may be leaked.

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L115).
