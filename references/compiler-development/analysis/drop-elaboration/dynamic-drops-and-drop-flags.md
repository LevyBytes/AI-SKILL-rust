# Dynamic drops and drop elaboration with drop flags

## Dynamic drops

According to [Rust Reference](../../../language/type-system/destructors/destructors.md):

> When an initialized variable or temporary goes out of scope, its destructor
> is run, or it is dropped. Assignment also runs the destructor of its
> left-hand operand, if it's initialized. If a variable has been partially
> initialized, only its initialized fields are dropped.

When building the MIR, the `Drop` and `DropAndReplace` terminators represent
places where drops may occur.
However, in this phase, the presence of these
terminators does not guarantee that a destructor will run.
That's because the target of a drop may be uninitialized (usually because it has been moved from)
before the terminator is reached.
In general, we cannot know at compile-time whether a variable is initialized.

```rust
let mut y = vec![];

{
    let x = vec![1, 2, 3];
    if std::process::id() % 2 == 0 {
        y = x; // conditionally move `x` into `y`
    }
} // `x` goes out of scope here. Should it be dropped?
```

In these cases, we need to keep track of whether a variable is initialized _dynamically_.
The rules are laid out in detail in [RFC 320: Non-zeroing dynamic drops](https://rust-lang.github.io/rfcs/0320-nonzeroing-dynamic-drop.html).

## Drop elaboration

One valid model for these rules is to keep a boolean flag (a "drop flag") for
every structural path that is used at any point in the function.
This flag is set when its path is initialized and is cleared when the path is moved from.
When a `Drop` occurs, we check the flags for every obligation associated with
the target of the `Drop` and call the associated `Drop` impl for those that are still applicable.

This process - transforming the newly built MIR with its imprecise `Drop` and
`DropAndReplace` terminators into one with drop flags - is known as drop elaboration.
When a MIR statement causes a variable to become initialized (or
uninitialized), drop elaboration inserts code that sets (or clears) the drop flag for that variable.
It wraps `Drop` terminators in conditionals that check the newly inserted drop flags.

Drop elaboration also splits `DropAndReplace` terminators into a `Drop` of the
target and a write of the newly dropped place.
This is somewhat unrelated to what we've discussed above.

Once this is complete, `Drop` terminators in the MIR correspond to a call to
the "drop glue" or "drop shim" for the type of the dropped place.
The drop glue for a type calls the `Drop` impl for that type (if one exists), and then
recursively calls the drop glue for all fields of that type.

Source: [`drop-elaboration`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/mir/drop-elaboration.md).
