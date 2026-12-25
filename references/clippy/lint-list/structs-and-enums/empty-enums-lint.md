# `clippy::empty_enums` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: enum with no variants

## What it does

Checks for `enum`s with no variants, which therefore are uninhabited types
(cannot be instantiated).

## Why is this bad?

* If you only want a type which can’t be instantiated, you should use [`!`](../../../core/primitive-types/never-type/never-type.md)
  (the primitive type "never"), because [`!`](../../../core/primitive-types/never-type/never-type.md) has more extensive compiler support
  (type inference, etc.) and implementations of common traits.

* If you need to introduce a distinct type, consider using a [newtype](../../../book/advanced-features/advanced-types/type-safety-with-the-newtype-pattern.md) `struct`
  containing [`!`](../../../core/primitive-types/never-type/never-type.md) instead (`struct MyType(pub !)`), because it is more idiomatic
  to use a `struct` rather than an `enum` when an `enum` is unnecessary.

  If you do this, note that the [visibility](../../../language/names/visibility-and-privacy.md) of the [`!`](../../../core/primitive-types/never-type/never-type.md) field determines whether
  the uninhabitedness is visible in documentation, and whether it can be pattern
  matched to mark code unreachable. If the field is not visible, then the struct
  acts like any other struct with private fields.

For further information, visit
[the never type’s documentation](../../../core/primitive-types/never-type/never-type.md).

## Example

```rust,no_run
enum CannotExist {}
```

Use instead:

```rust,no_run
/// Use the `!` type directly...
type CannotExist = !;

/// ...or define a newtype which is distinct.
struct CannotExist2(pub !);
```

## Past names

- `clippy::empty_enum`

Source: [`empty_enums.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_enums.rs#L6).
