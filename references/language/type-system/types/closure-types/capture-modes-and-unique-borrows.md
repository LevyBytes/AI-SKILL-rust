# Capture modes and unique immutable borrows in captures

## Capture modes

r[type.closure.capture]

r[type.closure.capture.intro]
A *capture mode* determines how a [place expression](../../../statements-and-expressions/expressions/place-and-value-expressions.md#place-expressions-and-value-expressions) from the environment is borrowed or moved into the closure. The capture modes are:

1. Immutable borrow (`ImmBorrow`) --- The place expression is captured as a [shared reference](../pointer-types.md#references--and-mut).
2. Unique immutable borrow (`UniqueImmBorrow`) --- This is similar to an immutable borrow, but must be unique as described [below](#unique-immutable-borrows-in-captures).
3. Mutable borrow (`MutBorrow`) --- The place expression is captured as a [mutable reference](../pointer-types.md#mutable-references-mut).
4. Move (`ByValue`) --- The place expression is captured by [moving the value](../../../statements-and-expressions/expressions/moved-and-copied-types.md#moved-and-copied-types) into the closure.

r[type.closure.capture.precedence]
Place expressions from the environment are captured from the first mode that is compatible with how the captured value is used inside the closure body. The mode is not affected by the code surrounding the closure, such as the lifetimes of involved variables or fields, or of the closure itself.

### `Copy` values

r[type.closure.capture.copy]

Values that implement [`Copy`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy) that are moved into the closure are captured with the `ImmBorrow` mode.

```rust
let x = [0; 1024];
let c = || {
    let y = x; // x captured by ImmBorrow
};
```

### Async input capture

r[type.closure.async.input]

Async closures always capture all input arguments, regardless of whether or not they are used within the body.

## Unique immutable borrows in captures

r[type.closure.unique-immutable]

Captures can occur by a special kind of borrow called a _unique immutable borrow_, which cannot be used anywhere else in the language and cannot be written out explicitly. It occurs when modifying the referent of a mutable reference, as in the following example:

```rust
let mut b = false;
let x = &mut b;
let mut c = || {
    // An ImmBorrow and a MutBorrow of `x`.
    let a = &x;
    *x = true; // `x` captured by UniqueImmBorrow
};
// The following line is an error:
// let y = &x;
c();
// However, the following is OK.
let z = &x;
```

In this case, borrowing `x` mutably is not possible, because `x` is not `mut`. But at the same time, borrowing `x` immutably would make the assignment illegal, because a `& &mut` reference might not be unique, so it cannot safely be used to modify a value. So a unique immutable borrow is used: it borrows `x` immutably, but like a mutable borrow, it must be unique.

In the above example, uncommenting the declaration of `y` will produce an error because it would violate the uniqueness of the closure's borrow of `x`; the declaration of z is valid because the closure's lifetime has expired at the end of the block, releasing the borrow.

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#capture-modes).
