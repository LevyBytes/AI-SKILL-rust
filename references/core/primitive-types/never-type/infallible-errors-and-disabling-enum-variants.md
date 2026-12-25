# Primitive type `never`: infallible errors with `Result<T, !>` and disabled enum variants

## Infallible errors & disabling enum variants

The never type can also be used to mark operations as infallible.

Consider the [`FromStr`](../../str/from-str-trait.md) trait:

```rust
trait FromStr: Sized {
    type Err;
    fn from_str(s: &str) -> Result<Self, Self::Err>;
}
```

When implementing this trait for [`String`](../../../alloc/string/string-struct/string-struct.md), we need to pick a type for
[`Err`](../../str/from-str-and-err.md#err). And since converting a string into a string will never result in an
error, we would like to guarantee to the caller that we never return [`Err(_)`](../../result/result-enum/result-enum.md).

One way to do this is to set the error type to `!`. Since the never type has no values, the
[`Err`](../../result/result-enum/result-enum.md) variant of a [`Result<T, !>`](../../result/result-enum/result-enum.md) cannot be constructed either. Moreover, the compiler can
recognise this fact, and doesn't require you to handle the [`Err`](../../result/result-enum/result-enum.md) case:

```rust
# use std::str::FromStr;
// we can exhaustively pattern match with just `Ok`
let Ok(s) = String::from_str("hello");
```

The same works for any enum, not just [`Result`](../../result/result-enum/result-enum.md), and also for any uninhabited type, not just
`!`:

```rust
// An enum with no variants is an example of an uninhabited type
enum Void {}

enum Onomatopoeias {
    // This variant can't be created and thus doesn't have to be matched
    Miu(!),
    // It doesn't matter if there are other fields,
    // as long as at least one of them is uninhabited
    Nya(u32, !),
    // Other uninhabited types have the same effect as the never type
    Mjau(Void),

    // Variants without uninhabited fields have to be handled as usual of course
    Miaow,
    // Even though `!` is uninhabited, `Option<!>` is inhabited by the `None` variant
    Myaaoo(Option<!>)
}

use Onomatopoeias::*;

_ = |x: Onomatopoeias| match x {
    Miaow => 0,
    Myaaoo(None) => 1,
};
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
