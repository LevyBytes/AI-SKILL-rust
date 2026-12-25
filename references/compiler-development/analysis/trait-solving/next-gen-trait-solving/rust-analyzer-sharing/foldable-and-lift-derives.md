# rust-analyzer: `TypeFoldable_Generic` and `Lift_Generic` derives

## `trait TypeFoldable` and `TypeFoldable_Generic`

The trait is implemented by things that need to embed types.
This concept is discussed in detail [here](../../../type-foldable-and-type-folder.md) and can be
[followed in the source](https://github.com/rust-lang/rust/blob/0913b18e489ac1011b580e31fa5559654be12bfc/compiler/rustc_type_ir/src/fold.rs#L71).

`TypeFoldable_Generic` derives `rustc_type_ir::TypeFoldable<I>` for a struct or enum.

It consumes a value and reconstructs the same struct or enum variant after folding its fields.
It generates both fallible and infallible folding methods.

Use `#[type_foldable(identity)]` for a field whose value must be preserved unchanged.
The macro moves that field directly into the reconstructed value
instead of passing it to the folder.
Its type therefore does not need to implement `TypeFoldable<I>`.

For an enum, the generated match contains one reconstruction arm per variant.

## `trait Lift` and `Lift_Generic`

The trait has a method `lift_to_interner(...)`.
As the name suggests, it should 'lift' something to the interner.
[See here](../../../../high-level-compiler-architecture/memory-management-in-rustc.md) to read more about the interner [and here for the source](https://github.com/rust-lang/rust/blob/0913b18e489ac1011b580e31fa5559654be12bfc/compiler/rustc_type_ir/src/lift.rs#L18).

The macro `Lift_Generic` derives `Lift` for a struct or enum, with three non-obvious considerations:

1. The generic parameters `I` and `J` are reserved for `I: Interner` and `J`
   being the interner it is being lifted to.
2. `PhantomData` is handled automatically, creating a new `PhantomData`.
   But it _has_ to be used in the fully unqualified form -- you cannot use
   `std::marker::PhantomData` directly in the field.
3. The bounds are deliberately written as associated type bounds on the `Interner`
   trait rather than as `where` clauses on `LiftInto`.
   Given only `I: LiftInto<J>`,
   Rust can then treat bounds such as the following as implied:

```rust
I::Ty: Lift<J, Lifted = J::Ty>
I::Const: Lift<J, Lifted = J::Const>
```

This allows `Lift_Generic` to emit the bound `I: LiftInto<J>` while still
calling `lift_to_interner` on fields of type `I::Ty`, `I::Const`, and the other
declared associated types.
It also guarantees that each call produces the
destination field type expected after the derive rewrites `I::Assoc` to `J::Assoc`.

Without `declare_lift_into!`, the derive would need to generate a separate bound
for every interner-associated type used by every field.
If a new `Interner` associated type is expected to work with `Lift_Generic`, it needs an appropriate
`Lift` implementation and normally needs to be included in the `declare_lift_into!` invocation.

If you want to ignore a field, such as a primitive like a `u32` which can't be
lifted you can skip the field with `#[lift(ignore)]`.

Source: [`sharing-crates-with-rust-analyzer`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/solve/sharing-crates-with-rust-analyzer.md#trait-typefoldable-and-typefoldable_generic).
