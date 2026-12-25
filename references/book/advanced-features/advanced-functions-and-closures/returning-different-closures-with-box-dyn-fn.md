# Returning different closures with `Box<dyn Fn>`

The error message tells us that whenever we return an `impl Trait`, Rust
creates a unique _opaque type_, a type where we cannot see into the details of
what Rust constructs for us, nor can we guess the type Rust will generate to
write ourselves. So, even though these functions return closures that implement
the same trait, `Fn(i32) -> i32`, the opaque types Rust generates for each are
distinct. (This is similar to how Rust produces different concrete types for
distinct async blocks even when they have the same output type, as we saw in
[“The `Pin` Type and the `Unpin` Trait”](../../fundamentals-of-asynchronous-programming/yielding-and-timeouts/a-future-starved-by-slow-synchronous-work.md) in
Chapter 17.) We have seen a solution to this problem a few times now: We can
use a trait object, as in Listing 20-34.

```rust
# fn main() {
#     let handlers = vec![returns_closure(), returns_initialized_closure(123)];
#     for handler in handlers {
#         let output = handler(5);
#         println!("{output}");
#     }
# }
#
fn returns_closure() -> Box<dyn Fn(i32) -> i32> {
    Box::new(|x| x + 1)
}

fn returns_initialized_closure(init: i32) -> Box<dyn Fn(i32) -> i32> {
    Box::new(move |x| x + init)
}
```

Listing 20-34: Creating a `Vec<T>` of closures defined by functions that return `Box<dyn Fn>` so that they have the same type

This code will compile just fine. For more about trait objects, refer to the
section [“Using Trait Objects To Abstract over Shared
Behavior”](../../object-oriented-programming-features/using-trait-objects-to-abstract-over-shared.md) in Chapter 18.

Next, let’s look at macros!

Source: [`ch20-04`](https://doc.rust-lang.org/1.100.1/book/ch20-04-advanced-functions-and-closures.html#returning-closures).
