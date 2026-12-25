# Testcase: unit clarification with a phantom type parameter

A useful method of unit conversions can be examined by implementing `Add`
with a phantom type parameter. The `Add` `trait` is examined below:

```rust,ignore
// This construction would impose: `Self + RHS = Output`
// where RHS defaults to Self if not specified in the implementation.
pub trait Add<RHS = Self> {
    type Output;

    fn add(self, rhs: RHS) -> Self::Output;
}

// `Output` must be `T<U>` so that `T<U> + T<U> = T<U>`.
impl<U> Add for T<U> {
    type Output = T<U>;
    ...
}
```

The whole implementation:

The full example is in [unit-clarification-with-phantom-types-example.rs](../../../assets/by-example/unit-clarification-with-phantom-types-example.rs), 48 lines. It is marked `editable` upstream.

## See also:

[Borrowing (`&`)](../scoping-rules/borrowing.md), [Bounds (`X: Y`)](bounds.md), [enum](../custom-types/enums.md), [impl & self](../functions/associated-functions-and-methods.md),
[Overloading](../traits/operator-overloading.md), [ref](../scoping-rules/the-ref-pattern.md), [Traits (`X for Y`)](../traits/traits.md), and [TupleStructs](../custom-types/structures.md).

Source: [`testcase_units`](https://doc.rust-lang.org/1.100.1/rust-by-example/generics/phantom/testcase_units.html).
