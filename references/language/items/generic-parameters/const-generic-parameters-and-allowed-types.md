# Const generics: parameters and allowed types

r[items.generics.const]

r[items.generics.const.intro]
*Const generic parameters* allow items to be generic over constant values.

r[items.generics.const.namespace]
The const identifier introduces a name in the [value namespace](../../names/namespaces.md) for the constant parameter, and all instances of the item must be instantiated with a value of the given type.

r[items.generics.const.allowed-types]
The only allowed types of const parameters are `u8`, `u16`, `u32`, `u64`, `u128`, `usize`, `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `char` and `bool`.

r[items.generics.const.use]
Const parameters can be used anywhere a [const item](../constant-items/constant-items.md) can be used, with the exception that when used in a [type](../../type-system/types/types.md) or [array repeat expression](../../statements-and-expressions/expressions/array-expressions.md), it must be standalone (as described below). That is, they are allowed in the following places:

1. As an applied const to any type which forms a part of the signature of the item in question.
2. As part of a const expression used to define an [associated const](../associated-items/associated-constants.md#associated-constants), or as a parameter to an [associated type](../associated-items/associated-type-declarations-and-definitions.md).
3. As a value in any runtime expression in the body of any functions in the item.
4. As a parameter to any type used in the body of any functions in the item.
5. As a part of the type of any fields in the item.

```rust
// Examples where const generic parameters can be used.

// Used in the signature of the item itself.
fn foo<const N: usize>(arr: [i32; N]) {
    // Used as a type within a function body.
    let x: [i32; N];
    // Used as an expression.
    println!("{}", N * 2);
}

// Used as a field of a struct.
struct Foo<const N: usize>([i32; N]);

impl<const N: usize> Foo<N> {
    // Used as an associated constant.
    const CONST: usize = N * 4;
}

trait Trait {
    type Output;
}

impl<const N: usize> Trait for Foo<N> {
    // Used as an associated type.
    type Output = [i32; N];
}
```

```rust,compile_fail
// Examples where const generic parameters cannot be used.
fn foo<const N: usize>() {
    // Cannot use in item definitions within a function body.
    const BAD_CONST: [usize; N] = [1; N];
    static BAD_STATIC: [usize; N] = [1; N];
    fn inner(bad_arg: [usize; N]) {
        let bad_value = N * 2;
    }
    type BadAlias = [usize; N];
    struct BadStruct([usize; N]);
}
```

r[items.generics.const.standalone]
As a further restriction, const parameters may only appear as a standalone argument inside of a [type](../../type-system/types/types.md) or [array repeat expression](../../statements-and-expressions/expressions/array-expressions.md). In those contexts, they may only be used as a single segment [path expression](../../statements-and-expressions/expressions/path-expressions.md), possibly inside a [block](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) (such as `N` or `{N}`). That is, they cannot be combined with other expressions.

```rust,compile_fail
// Examples where const parameters may not be used.

// Not allowed to combine in other expressions in types, such as the
// arithmetic expression in the return type here.
fn bad_function<const N: usize>() -> [u8; {N + 1}] {
    // Similarly not allowed for array repeat expressions.
    [1; {N + 1}]
}
```

r[items.generics.const.argument]
A const argument in a [path](../../names/paths/simple-paths.md) specifies the const value to use for that item.

r[items.generics.const.argument-const-expr]
The argument must either be an [inferred const](const-arguments-braces-and-inference.md) or be a [const expression](../../constant-evaluation/constant-expressions.md#constant-expressions) of the type ascribed to the const parameter. The const expression must be a [block expression](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) (surrounded with braces) unless it is a single path segment (an [IDENTIFIER](../../lexical-structure/identifiers.md)) or a [literal](../../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md) (with a possibly leading `-` token).

Source: [`generics`](https://doc.rust-lang.org/1.100.1/reference/items/generics.html#const-generics).
