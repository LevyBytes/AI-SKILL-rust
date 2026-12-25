# Destructors: what is dropped and in which order

r[destructors]

r[destructors.intro]
When an [initialized](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md#initialized)&#32;[variable](../../memory-allocation-and-variables.md) or [temporary](../../statements-and-expressions/expressions/place-and-value-expressions.md#temporaries) goes out of [scope](drop-scopes.md), its *destructor* is run or it is *dropped*. [Assignment](../../statements-and-expressions/expressions/operator-expressions/basic-assignments.md#assignment-expressions) also runs the destructor of its left-hand operand, if it's initialized. If a variable has been partially initialized, only its initialized fields are dropped.

r[destructors.operation]
The destructor of a type `T` consists of:

1. If `T: Drop`, calling [`<T as core::ops::Drop>::drop`](../../../core/ops/drop-trait/drop-method-and-explicit-calls.md#drop)
2. Recursively running the destructor of all of its fields.
    * The fields of a [struct](../types/struct-types.md) are dropped in declaration order.
    * The fields of the active [enum variant](../types/enumerated-types.md) are dropped in declaration order.
    * The fields of a [tuple](../types/tuple-types.md) are dropped in order.
    * The elements of an [array](../types/array-types.md) or owned [slice](../types/slice-types.md) are dropped from the first element to the last.
    * The variables that a [closure](../types/closure-types/closure-types.md) captures by move are dropped in an unspecified order.
    * [Trait objects](../types/trait-objects.md) run the destructor of the underlying type.
    * Other types don't result in any further drops.

r[destructors.drop_in_place]
If a destructor must be run manually, such as when implementing your own smart pointer, [`core::ptr::drop_in_place`](../../../core/ptr/drop-in-place-function.md) can be used.

Some examples:

```rust
struct PrintOnDrop(&'static str);

impl Drop for PrintOnDrop {
    fn drop(&mut self) {
        println!("{}", self.0);
    }
}

let mut overwritten = PrintOnDrop("drops when overwritten");
overwritten = PrintOnDrop("drops when scope ends");

let tuple = (PrintOnDrop("Tuple first"), PrintOnDrop("Tuple second"));

let moved;
// No destructor run on assignment.
moved = PrintOnDrop("Drops when moved");
// Drops now, but is then uninitialized.
moved;

// Uninitialized does not drop.
let uninitialized: PrintOnDrop;

// After a partial move, only the remaining fields are dropped.
let mut partial_move = (PrintOnDrop("first"), PrintOnDrop("forgotten"));
// Perform a partial move, leaving only `partial_move.0` initialized.
core::mem::forget(partial_move.1);
// When partial_move's scope ends, only the first field is dropped.
```

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html).
