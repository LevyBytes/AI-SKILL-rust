# The Never Type That Never Returns: why `continue` fits any `match` arm type

Rust has a special type named `!` that’s known in type theory lingo as the
_empty type_ because it has no values. We prefer to call it the _never type_
because it stands in the place of the return type when a function will never
return. Here is an example:

```rust,noplayground
fn bar() -> ! {
    // --snip--
#     panic!();
}
```

This code is read as “the function `bar` returns never.” Functions that return
never are called _diverging functions_. We can’t create values of the type `!`,
so `bar` can never possibly return.

But what use is a type you can never create values for? Recall the code from
Listing 2-5, part of the number-guessing game; we’ve reproduced a bit of it
here in Listing 20-27.

```rust,ignore
        let guess: u32 = match guess.trim().parse() {
            Ok(num) => num,
            Err(_) => continue,
        };
```

Listing 20-27: A `match` with an arm that ends in `continue`

At the time, we skipped over some details in this code. In [“The `match`
Control Flow Construct”](../../enums-and-pattern-matching/the-match-control-flow-construct.md#the-match-control-flow-construct)
section in Chapter 6, we discussed that `match` arms must all return the same
type. So, for example, the following code doesn’t work:

```rust,ignore,does_not_compile
# fn main() {
#     let guess = "3";
    let guess = match guess.trim().parse() {
        Ok(_) => 5,
        Err(_) => "hello",
    };
# }
```

The type of `guess` in this code would have to be an integer _and_ a string,
and Rust requires that `guess` have only one type. So, what does `continue`
return? How were we allowed to return a `u32` from one arm and have another arm
that ends with `continue` in Listing 20-27?

Source: [`ch20-03`](https://doc.rust-lang.org/1.100.1/book/ch20-03-advanced-types.html#the-never-type-that-never-returns).
