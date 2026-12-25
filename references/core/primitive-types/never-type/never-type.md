# Primitive type `never`: code that does not return

Primitive type `never`.

Stable since 1.100.0.

The `!` type, also called "never".

`!` is the canonical uninhabited type. `!` represents the type of diverging computations --
computations which never resolve to any value.

Another way to look at it is that since `!` has no values (since it is uninhabited), it is a
marker for unreachable code.

For example, the exit function is defined as returning `!`, to signify that it doesn't return
normally (as it exits the process instead). Thus, any code following a call to [`exit`](../../../std/process/exit-function.md) is
unreachable. ([`panic!`](../../macros/panic-macro-and-examples.md) works the same way.)

Similarly, [`return`](../../../std/keywords/return-keyword.md), [`break`](../../../std/keywords/break-keyword.md), [`continue`](../../../std/keywords/loop-keyword.md), [`become`](../../../std/keywords/become-keyword.md), and infinite [`loop`](../../../std/keywords/loop-keyword.md) expressions
all have type `!`, as the code following them is unreachable.

```rust
fn meow() -> u32 {
    let _: ! = return 123;
    // code following the `return` is unreachable...
    // since it returns from the function
}
```

The `let` binding above is pointless, but shows that `return` expressions have type `!`.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
