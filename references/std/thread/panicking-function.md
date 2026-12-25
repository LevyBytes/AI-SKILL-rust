# `std::thread::panicking` function

```rust
#[must_use]
pub fn panicking() -> bool
```

`std::thread::panicking`. Stable since 1.0.0.

Determines whether the current thread is panicking.

This returns `true` both when the thread is unwinding due to a panic,
or executing a panic hook. Note that the latter case will still happen
when `panic=abort` is set.

A common use of this feature is to poison shared resources when writing
unsafe code, by checking `panicking` when the `drop` is called.

This is usually not needed when writing safe code, as [`Mutex`es](../sync/poison/mutex-struct/mutex-struct-and-examples.md)
already poison themselves when a thread panics while holding the lock.

This can also be used in multithreaded applications, in order to send a
message to other threads warning that a thread has panicked (e.g., for
monitoring purposes).

## Examples

```rust,should_panic
use std::thread;

struct SomeStruct;

impl Drop for SomeStruct {
    fn drop(&mut self) {
        if thread::panicking() {
            println!("dropped while unwinding");
        } else {
            println!("dropped while not unwinding");
        }
    }
}

{
    print!("a: ");
    let a = SomeStruct;
}

{
    print!("b: ");
    let b = SomeStruct;
    panic!()
}
```

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L220).
