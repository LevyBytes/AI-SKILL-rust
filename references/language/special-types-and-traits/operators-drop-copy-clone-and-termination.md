# Special traits for operators and values: `Deref`, `Drop`, `Copy`, `Clone` and `Termination`

## Operator traits

r[lang-types.ops]

The traits in [`std::ops`](../../core/ops/ops-module.md) and [`std::cmp`](../../core/cmp/cmp-module.md) are used to overload [operators](../statements-and-expressions/expressions/operator-expressions/operator-expressions.md), [indexing expressions](../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions), and [call expressions](../statements-and-expressions/expressions/call-expressions.md).

## `Deref` and `DerefMut`

r[lang-types.deref]

As well as overloading the unary `*` operator, [`Deref`](../../core/ops/deref-trait/deref-trait-and-example.md) and [`DerefMut`](../../core/ops/deref-trait/deref-mut-trait.md) are also used in [method resolution](../statements-and-expressions/expressions/method-call-expressions.md) and [deref coercions](../type-system/type-coercions/coercion-types.md).

## `Drop`

r[lang-types.drop]

The [`Drop`](../../core/ops/drop-trait/drop-trait.md) trait provides a [destructor](../type-system/destructors/destructors.md), to be run whenever a value of this type is to be destroyed.

## `Copy`

r[lang-types.copy]

r[lang-types.copy.intro]
The [`Copy`](../../core/marker/copy-trait/copy-trait.md) trait changes the semantics of a type implementing it.

r[lang-types.copy.behavior]
Values whose type implements `Copy` are copied rather than moved upon assignment.

r[lang-types.copy.constraint]
`Copy` can only be implemented for types which do not implement `Drop`, and whose fields are all `Copy`. For enums, this means all fields of all variants have to be `Copy`. For unions, this means all variants have to be `Copy`.

r[lang-types.copy.builtin-types]
`Copy` is implemented by the compiler for

r[lang-types.copy.tuple]

* [Tuples](../type-system/types/tuple-types.md) of `Copy` types

r[lang-types.copy.fn-pointer]

* [Function pointers](../type-system/types/function-pointer-types.md)

r[lang-types.copy.fn-item]

* [Function items](../type-system/types/function-item-types.md)

r[lang-types.copy.closure]

* [Closures](../type-system/types/closure-types/closure-types.md) that capture no values or that only capture values of `Copy` types

## `Clone`

r[lang-types.clone]

r[lang-types.clone.intro]
The [`Clone`](../../core/clone/clone-trait/clone-trait-and-additional-implementors.md) trait is a supertrait of `Copy`, so it also needs compiler generated implementations.

r[lang-types.clone.builtin-types]
It is implemented by the compiler for the following types:

r[lang-types.clone.builtin-copy]

* Types with a built-in `Copy` implementation (see above)

r[lang-types.clone.tuple]

* [Tuples](../type-system/types/tuple-types.md) of `Clone` types

r[lang-types.clone.closure]

* [Closures](../type-system/types/closure-types/closure-types.md) that only capture values of `Clone` types or capture no values from the environment

## `Termination`

r[lang-types.termination]

The [`Termination`](../../std/process/termination-trait.md) trait indicates the acceptable return types for the [main function](../main-functions-and-no-main.md) and [test functions](../attributes/testing/the-test-attribute.md#the-test-attribute).

Source: [`special-types-and-traits`](https://doc.rust-lang.org/1.100.1/reference/special-types-and-traits.html#operator-traits).
