# Documentation and use of the re-exported items

The API documentation that `cargo doc` generates for this crate will now list
and link re-exports on the front page, as shown in Figure 14-4, making the
`PrimaryColor` and `SecondaryColor` types and the `mix` function easier to find.

![Rendered documentation for the `art` crate with the re-exports on the front page](../../../assets/book/images/trpl14-04.png)

Figure 14-4: The front page of the documentation for `art`
that lists the re-exports

The `art` crate users can still see and use the internal structure from Listing
14-3 as demonstrated in Listing 14-4, or they can use the more convenient
structure in Listing 14-5, as shown in Listing 14-6.

Filename: src/main.rs

```rust,ignore
use art::PrimaryColor;
use art::mix;

fn main() {
    // --snip--
#     let red = PrimaryColor::Red;
#     let yellow = PrimaryColor::Yellow;
#     mix(red, yellow);
}
```

Listing 14-6: A program using the re-exported items from the `art` crate

In cases where there are many nested modules, re-exporting the types at the top
level with `pub use` can make a significant difference in the experience of
people who use the crate. Another common use of `pub use` is to re-export
definitions of a dependency in the current crate to make that crate's
definitions part of your crate’s public API.

Creating a useful public API structure is more an art than a science, and you
can iterate to find the API that works best for your users. Choosing `pub use`
gives you flexibility in how you structure your crate internally and decouples
that internal structure from what you present to your users. Look at some of
the code of crates you’ve installed to see if their internal structure differs
from their public API.

Source: [`ch14-02`](https://doc.rust-lang.org/1.100.1/book/ch14-02-publishing-to-crates-io.html#exporting-a-convenient-public-api).
