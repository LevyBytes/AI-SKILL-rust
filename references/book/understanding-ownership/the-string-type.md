# The `String` Type compared with string literals

To illustrate the rules of ownership, we need a data type that is more complex
than those we covered in the [“Data Types”](../common-programming-concepts/data-types/type-annotations-and-scalar-types.md#data-types) section
of Chapter 3. The types covered previously are of a known size, can be stored
on the stack and popped off the stack when their scope is over, and can be
quickly and trivially copied to make a new, independent instance if another
part of code needs to use the same value in a different scope. But we want to
look at data that is stored on the heap and explore how Rust knows when to
clean up that data, and the `String` type is a great example.

We’ll concentrate on the parts of `String` that relate to ownership. These
aspects also apply to other complex data types, whether they are provided by
the standard library or created by you. We’ll discuss non-ownership aspects of
`String` in [Chapter 8](../common-collections/strings/defining-strings.md).

We’ve already seen string literals, where a string value is hardcoded into our
program. String literals are convenient, but they aren’t suitable for every
situation in which we may want to use text. One reason is that they’re
immutable. Another is that not every string value can be known when we write
our code: For example, what if we want to take user input and store it? It is
for these situations that Rust has the `String` type. This type manages
data allocated on the heap and as such is able to store an amount of text that
is unknown to us at compile time. You can create a `String` from a string
literal using the `from` function, like so:

```rust
let s = String::from("hello");
```

The double colon `::` operator allows us to namespace this particular `from`
function under the `String` type rather than using some sort of name like
`string_from`. We’ll discuss this syntax more in the [“Methods”](../structs/defining-methods-in-an-impl-block.md) section of Chapter 5, and when we talk about namespacing with
modules in [“Paths for Referring to an Item in the Module
Tree”](../packages-crates-and-modules/absolute-and-relative-paths-to-a-function.md) in Chapter 7.

This kind of string _can_ be mutated:

```rust
# fn main() {
    let mut s = String::from("hello");

    s.push_str(", world!"); // push_str() appends a literal to a String

    println!("{s}"); // this will print `hello, world!`
# }
```

So, what’s the difference here? Why can `String` be mutated but literals
cannot? The difference is in how these two types deal with memory.

Source: [`ch04-01`](https://doc.rust-lang.org/1.100.1/book/ch04-01-what-is-ownership.html#the-string-type).
