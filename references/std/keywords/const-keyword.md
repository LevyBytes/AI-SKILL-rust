# Keyword `const`

Compile-time constants, compile-time blocks, compile-time evaluable functions, and raw pointers.

## Compile-time constants

Sometimes a certain value is used many times throughout a program, and it can become
inconvenient to copy it over and over. What's more, it's not always possible or desirable to
make it a variable that gets carried around to each function that needs it. In these cases, the
`const` keyword provides a convenient alternative to code duplication:

```rust
const THING: u32 = 0xABAD1DEA;

let foo = 123 + THING;
```

Constants must be explicitly typed; unlike with `let`, you can't ignore their type and let the
compiler figure it out. Any constant value can be defined in a `const`, which in practice happens
to be most things that would be reasonable to have in a constant (barring `const fn`s). For
example, you can't have a [`File`](../fs/file-struct/file-struct.md) as a `const`.

The only lifetime allowed in a constant is `'static`, which is the lifetime that encompasses
all others in a Rust program. For example, if you wanted to define a constant string, it would
look like this:

```rust
const WORDS: &'static str = "hello rust!";
```

Thanks to static lifetime elision, you usually don't have to explicitly use `'static`:

```rust
const WORDS: &str = "hello convenience!";
```

`const` items look remarkably similar to `static` items, which introduces some confusion as
to which one should be used at which times. To put it simply, constants are inlined wherever
they're used, making using them identical to simply replacing the name of the `const` with its
value. Static variables, on the other hand, point to a single location in memory, which all
accesses share. This means that, unlike with constants, they can't have destructors, and act as
a single value across the entire codebase.

Constants, like statics, should always be in `SCREAMING_SNAKE_CASE`.

For more detail on `const`, see the [Rust Book](../../book/common-programming-concepts/variables/declaring-constants.md) or the [Reference](../../language/items/constant-items/constant-items.md).

## Compile-time blocks

The `const` keyword can also be used to define a block of code that is evaluated at compile time.
This is useful for ensuring certain computations are completed before optimizations happen, as well as
before runtime. For more details, see the [Reference](../../language/statements-and-expressions/expressions/block-expressions/const-blocks.md#const-blocks).

## Compile-time evaluable functions

The other main use of the `const` keyword is in `const fn`. This marks a function as being
callable in the body of a `const` or `static` item and in array initializers (commonly called
"const contexts"). `const fn` are restricted in the set of operations they can perform, to
ensure that they can be evaluated at compile-time. See the [Reference](../../language/constant-evaluation/constant-expressions.md) for more
detail.

Turning a `fn` into a `const fn` has no effect on run-time uses of that function.

## raw pointers

The `const` keyword is also used in raw pointers in combination with `mut`, as seen in `*const T` and `*mut T`. More about `const` as used in raw pointers can be read at the Rust docs for the [pointer primitive](../../core/primitive-types/pointer-type/pointer-type.md).

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L176).
