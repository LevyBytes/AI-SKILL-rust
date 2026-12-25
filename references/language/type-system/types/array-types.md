# Array types

r[type.array]

r[type.array.syntax]

```grammar,types
ArrayType -> `[` Type `;` Expression `]`
```

r[type.array.intro]
An array is a fixed-size sequence of `N` elements of type `T`. The array type is written as `[T; N]`.

r[type.array.constraint]
The size is a [constant expression](../../constant-evaluation/constant-expressions.md#constant-expressions) that evaluates to a [`usize`](numeric-types.md#machine-dependent-integer-types).

Examples:

```rust
// A stack-allocated array
let array: [i32; 3] = [1, 2, 3];

// A heap-allocated array, coerced to a slice
let boxed_array: Box<[i32]> = Box::new([1, 2, 3]);
```

r[type.array.index]
All elements of arrays are always initialized, and access to an array is always bounds-checked in safe methods and operators.

> [!NOTE]
> The [`Vec<T>`](../../../alloc/vec/vec-struct/vec-struct.md) standard library type provides a heap-allocated resizable array type.

Source: [`array`](https://doc.rust-lang.org/1.100.1/reference/types/array.html).
