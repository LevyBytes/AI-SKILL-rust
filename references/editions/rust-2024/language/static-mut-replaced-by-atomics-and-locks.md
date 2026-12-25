# Alternatives to `static mut`: don't use globals, atomics, Mutex or RwLock

## Alternatives

Wherever possible, it is **strongly recommended** to use instead an *immutable* `static` of a type that provides *interior mutability* behind some *locally-reasoned abstraction* (which greatly reduces the complexity of ensuring that Rust's mutability XOR aliasing requirement is upheld).

In situations where no locally-reasoned abstraction is possible and you are therefore compelled still to reason globally about accesses to your `static` variable, you must now use raw pointers such as can be obtained via the [`&raw const` or `&raw mut` operators](../../../language/statements-and-expressions/expressions/operator-expressions/raw-borrow-operators.md).  By first obtaining a raw pointer rather than directly taking a reference, (the safety requirements of) accesses through that pointer will be more familiar to `unsafe` developers and can be deferred until/limited to smaller regions of code.

Note that the following examples are just illustrations and are not intended as full-fledged implementations. Do not copy these as-is. There are details for your specific situation that may require alterations to fit your needs. These are intended to help you see different ways to approach your problem.

It is recommended to read the documentation for the specific types in the standard library, the reference on [undefined behavior](../../../language/unsafety/behavior-considered-undefined.md), the [Rustonomicon](../../../unsafe-rust/the-rustonomicon.md), and if you are having questions to reach out on one of the Rust forums such as the [Users Forum](https://users.rust-lang.org/).

## Don't use globals

This is probably something you already know, but if possible it is best to avoid mutable global state. Of course this can be a little more awkward or difficult at times, particularly if you need to pass a mutable reference around between many functions.

## Atomics

The [atomic types](../../../core/sync/atomic/atomic-module.md) provide integers, pointers, and booleans that can be used in a `static` (without `mut`).

```rust,edition2024
# use std::sync::atomic::Ordering;
# use std::sync::atomic::AtomicU64;

// Change from this:
//   static mut COUNTER: u64 = 0;
// to this:
static COUNTER: AtomicU64 = AtomicU64::new(0);

fn main() {
    // Be sure to analyze your use case to determine the correct Ordering to use.
    COUNTER.fetch_add(1, Ordering::Relaxed);
}
```

## Mutex or RwLock

When your type is more complex than an atomic, consider using a [`Mutex`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) or [`RwLock`](../../../std/sync/poison/rw-lock-struct/rw-lock-struct.md) to ensure proper access to the global value.

```rust,edition2024
# use std::sync::Mutex;
# use std::collections::VecDeque;

// Change from this:
//     static mut QUEUE: VecDeque<String> = VecDeque::new();
// to this:
static QUEUE: Mutex<VecDeque<String>> = Mutex::new(VecDeque::new());

fn main() {
    QUEUE.lock().unwrap().push_back(String::from("abc"));
    let first = QUEUE.lock().unwrap().pop_front();
}
```

Source: [`static-mut-references`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/static-mut-references.html#alternatives).
