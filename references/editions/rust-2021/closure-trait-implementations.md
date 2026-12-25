# Disjoint capture: trait implementations of closures

Closures automatically implement the following traits based on what values they capture:

- [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md): if all captured values are `Clone`.
- [Auto traits](../../language/special-types-and-traits/send-sync-auto-traits-and-sized.md#auto-traits) like [`Send`](../../core/marker/send-trait.md), [`Sync`](../../core/marker/sync-trait.md), and [`UnwindSafe`](../../core/panic/unwind-safe-and-ref-unwind-safe.md): if all captured values implement the given trait.

In Rust 2021, since different values are being captured, this can affect what traits a closure will implement. The migration lints test each closure to see whether it would have implemented a given trait before and whether it still implements it now; if they find that a trait used to be implemented but no longer is, then "dummy lets" are inserted.

For instance, a common way to allow passing around raw pointers between threads is to wrap them in a struct and then implement `Send`/`Sync` auto trait for the wrapper. The closure that is passed to `thread::spawn` uses the specific fields within the wrapper but the entire wrapper is captured regardless. Since the wrapper is `Send`/`Sync`, the code is considered safe and therefore compiles successfully.

With disjoint captures, only the specific field mentioned in the closure gets captured, which wasn't originally `Send`/`Sync` defeating the purpose of the wrapper.

```rust
use std::thread;

struct Ptr(*mut i32);
unsafe impl Send for Ptr {}


let mut x = 5;
let px = Ptr(&mut x as *mut i32);

let c = thread::spawn(move || {
    unsafe {
        *(px.0) += 10;
    }
}); // Closure captured px.0 which is not Send
```

Source: [`disjoint-capture-in-closures`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2021/disjoint-capture-in-closures.html#trait-implementations).
