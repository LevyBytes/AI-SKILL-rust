# Capture precision and shared prefix

## Capture precision

r[type.closure.capture.precision.capture-path]
A *capture path* is a sequence starting with a variable from the environment followed by zero or more place projections from that variable.

r[type.closure.capture.precision.place-projection]
A *place projection* is a [field access](../../../statements-and-expressions/expressions/field-access-expressions.md), [tuple index](../../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md#tuple-indexing-expressions), [dereference](../../../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md) (and automatic dereferences), [array or slice index](../../../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) expression, or [pattern destructuring](../../../patterns/destructuring.md) applied to a variable.

> [!NOTE]
> In `rustc`, pattern destructuring desugars into a series of dereferences and field or element accesses.

r[type.closure.capture.precision.intro]
The closure borrows or moves the capture path, which may be truncated based on the rules described below.

For example:

```rust
struct SomeStruct {
    f1: (i32, i32),
}
let s = SomeStruct { f1: (1, 2) };

let c = || {
    let x = s.f1.1; // s.f1.1 captured by ImmBorrow
};
c();
```

Here the capture path is the local variable `s`, followed by a field access `.f1`, and then a tuple index `.1`. This closure captures an immutable borrow of `s.f1.1`.

## Shared prefix

r[type.closure.capture.precision.shared-prefix]

In the case where a capture path and one of the ancestors of that path are both captured by a closure, the ancestor path is captured with the highest capture mode among the two captures, `CaptureMode = max(AncestorCaptureMode, DescendantCaptureMode)`, using the strict weak ordering:

`ImmBorrow < UniqueImmBorrow < MutBorrow < ByValue`

Note that this might need to be applied recursively.

```rust
// In this example, there are three different capture paths with a shared ancestor:
# fn move_value<T>(_: T){}
let s = String::from("S");
let t = (s, String::from("T"));
let mut u = (t, String::from("U"));

let c = || {
    println!("{:?}", u); // u captured by ImmBorrow
    u.1.truncate(0); // u.1 captured by MutBorrow
    move_value(u.0.0); // u.0.0 captured by ByValue
};
c();
```

Overall this closure will capture `u` by `ByValue`.

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#capture-precision).
