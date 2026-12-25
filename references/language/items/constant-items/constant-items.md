# Constant items and their evaluation

## Constant items

r[items.const]

r[items.const.syntax]

```grammar,items
ConstantItem ->
    `const` ( IDENTIFIER | `_` ) `:` Type ( `=` Expression )? `;`
```

r[items.const.intro]
A *constant item* is an optionally named _[constant value](../../constant-evaluation/constant-expressions.md#constant-expressions)_ which is not associated with a specific memory location in the program.

r[items.const.behavior]
Constants are essentially inlined wherever they are used, meaning that they are copied directly into the relevant context when used. This includes use of constants from external crates, and non-[`Copy`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy) types. References to the same constant are not necessarily guaranteed to refer to the same memory address.

r[items.const.namespace]
The constant declaration defines the constant value in the [value namespace](../../names/namespaces.md) of the module or block where it is located.

r[items.const.static]
Constants must be explicitly typed. The type must have a `'static` lifetime: any references in the initializer must have `'static` lifetimes. References in the type of a constant default to `'static` lifetime; see [static lifetime elision](../../type-system/lifetime-elision/const-and-static-elision.md#const-and-static-elision).

r[items.const.static-temporary]
A reference to a constant will have `'static` lifetime if the constant value is eligible for [promotion](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md); otherwise, a temporary will be created.

```rust
const BIT1: u32 = 1 << 0;
const BIT2: u32 = 1 << 1;

const BITS: [u32; 2] = [BIT1, BIT2];
const STRING: &'static str = "bitstring";

struct BitsNStrings<'a> {
    mybits: [u32; 2],
    mystring: &'a str,
}

const BITS_N_STRINGS: BitsNStrings<'static> = BitsNStrings {
    mybits: BITS,
    mystring: STRING,
};
```

r[items.const.expr-omission]
The constant expression may only be omitted in a [trait definition](../traits/traits.md).

## Evaluation

r[items.const.eval]

[Free](../../appendices/glossary/names-items-crates-and-modules.md#free-item) constants are always [evaluated](../../constant-evaluation/constant-expressions.md) at compile-time to surface panics. This happens even within an unused function:

```rust,compile_fail
// Compile-time panic
const PANIC: () = std::unimplemented!();

fn unused_generic_function<T>() {
    // A failing compile-time assertion
    const _: () = assert!(usize::BITS == 0);
}
```

Source: [`constant-items`](https://doc.rust-lang.org/1.100.1/reference/items/constant-items.html).
