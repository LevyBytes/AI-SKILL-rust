# `std::pin`: what "moving" and "pinning" mean

## What is "*moving*"?

When we say a value is *moved*, we mean that the compiler copies, byte-for-byte, the
value from one location to another. In a purely mechanical sense, this is identical to
[`Copy`](../marker/copy-trait/copy-trait.md)ing a value from one place in memory to another. In Rust, "move" carries with it the
semantics of ownership transfer from one variable to another, which is the key difference
between a [`Copy`](../marker/copy-trait/copy-trait.md) and a move. For the purposes of this module's documentation, however, when
we write *move* in italics, we mean *specifically* that the value has *moved* in the mechanical
sense of being located at a new place in memory.

All values in Rust are trivially *moveable*. This means that the address at which a value is
located is not necessarily stable in between borrows. The compiler is allowed to *move* a value
to a new address without running any code to notify that value that its address
has changed. Although the compiler will not insert memory *moves* where no semantic move has
occurred, there are many places where a value *may* be moved. For example, when doing
assignment or passing a value into a function.

```rust
#[derive(Default)]
struct AddrTracker(Option<usize>);

impl AddrTracker {
    // If we haven't checked the addr of self yet, store the current
    // address. If we have, confirm that the current address is the same
    // as it was last time, or else panic.
    fn check_for_move(&mut self) {
        let current_addr = self as *mut Self as usize;
        match self.0 {
            None => self.0 = Some(current_addr),
            Some(prev_addr) => assert_eq!(prev_addr, current_addr),
        }
    }
}

// Create a tracker and store the initial address
let mut tracker = AddrTracker::default();
tracker.check_for_move();

// Here we shadow the variable. This carries a semantic move, and may therefore also
// come with a mechanical memory *move*
let mut tracker = tracker;

// May panic!
// tracker.check_for_move();
```

In this sense, Rust does not guarantee that `check_for_move()` will never panic, because the
compiler is permitted to *move* `tracker` in many situations.

Common smart-pointer types such as [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) and [`&mut T`](../primitive-types/reference-type/reference-type.md) also allow *moving* the underlying
*value* they point at: you can move out of a [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), or you can use [`mem::replace`](../mem/replace-function.md) to
move a `T` out of a [`&mut T`](../primitive-types/reference-type/reference-type.md). Therefore, putting a value (such as `tracker` above) behind a
pointer isn't enough on its own to ensure that its address does not change.

## What is "pinning"?

We say that a value has been *pinned* when it has been put into a state where it is guaranteed
to remain *located at the same place in memory* from the time it is pinned until its
[`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) is called.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
