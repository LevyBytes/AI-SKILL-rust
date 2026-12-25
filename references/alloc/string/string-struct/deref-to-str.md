# `String`: `Deref` to `str` and passing `&String` as `&str`

## Deref

`String` implements [`Deref<Target = str>`](../../../core/ops/deref-trait/deref-trait-and-example.md), and so inherits all of [`str`](../../../core/primitive-types/str-type/str-type.md)'s
methods. In addition, this means that you can pass a `String` to a
function which takes a [`&str`](../../../core/primitive-types/str-type/str-type.md) by using an ampersand (`&`):

```rust
fn takes_str(s: &str) { }

let s = String::from("Hello");

takes_str(&s);
```

This will create a [`&str`](../../../core/primitive-types/str-type/str-type.md) from the `String` and pass it in. This
conversion is very inexpensive, and so generally, functions will accept
[`&str`](../../../core/primitive-types/str-type/str-type.md)s as arguments unless they need a `String` for some specific
reason.

In certain cases Rust doesn't have enough information to make this
conversion, known as [`Deref`](../../../core/ops/deref-trait/deref-trait-and-example.md) coercion. In the following example a string
slice [`&'a str`](../../../core/primitive-types/str-type/str-type.md) implements the trait `TraitExample`, and the function
`example_func` takes anything that implements the trait. In this case Rust
would need to make two implicit conversions, which Rust doesn't have the
means to do. For that reason, the following example will not compile.

```rust,compile_fail,E0277
trait TraitExample {}

impl<'a> TraitExample for &'a str {}

fn example_func<A: TraitExample>(example_arg: A) {}

let example_string = String::from("example_string");
example_func(&example_string);
```

There are two options that would work instead. The first would be to
change the line `example_func(&example_string);` to
`example_func(example_string.as_str());`, using the method [`as_str()`](conversions/as-str-and-as-mut-str.md#as_str)
to explicitly extract the string slice containing the string. The second
way changes `example_func(&example_string);` to
`example_func(&*example_string);`. In this case we are dereferencing a
`String` to a [`str`](../../../core/primitive-types/str-type/str-type.md), then referencing the [`str`](../../../core/primitive-types/str-type/str-type.md) back to
[`&str`](../../../core/primitive-types/str-type/str-type.md). The second way is more idiomatic, however both work to do the
conversion explicitly rather than relying on the implicit conversion.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L353).
