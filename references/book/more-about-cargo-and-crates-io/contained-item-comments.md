# Contained Item Comments with `//!`

The style of doc comment `//!` adds documentation to the item that *contains*
the comments rather than to the items *following* the comments. We typically
use these doc comments inside the crate root file (_src/lib.rs_ by convention)
or inside a module to document the crate or the module as a whole.

For example, to add documentation that describes the purpose of the `my_crate`
crate that contains the `add_one` function, we add documentation comments that
start with `//!` to the beginning of the _src/lib.rs_ file, as shown in Listing
14-2.

Filename: src/lib.rs

```rust,ignore
//! # My Crate
//!
//! `my_crate` is a collection of utilities to make performing certain
//! calculations more convenient.

/// Adds one to the number given.
// --snip--
# ///
# /// # Examples
# ///
# /// ```
# /// let arg = 5;
# /// let answer = my_crate::add_one(arg);
# ///
# /// assert_eq!(6, answer);
# /// ```
# pub fn add_one(x: i32) -> i32 {
#     x + 1
# }
```

Listing 14-2: The documentation for the `my_crate` crate as a whole

Notice there isn’t any code after the last line that begins with `//!`. Because
we started the comments with `//!` instead of `///`, we’re documenting the item
that contains this comment rather than an item that follows this comment. In
this case, that item is the _src/lib.rs_ file, which is the crate root. These
comments describe the entire crate.

When we run `cargo doc --open`, these comments will display on the front page
of the documentation for `my_crate` above the list of public items in the
crate, as shown in Figure 14-2.

Documentation comments within items are useful for describing crates and
modules especially. Use them to explain the overall purpose of the container to
help your users understand the crate’s organization.

![Rendered HTML documentation with a comment for the crate as a whole](../../../assets/book/images/trpl14-02.png)

Figure 14-2: The rendered documentation for `my_crate`,
including the comment describing the crate as a whole

Source: [`ch14-02`](https://doc.rust-lang.org/1.100.1/book/ch14-02-publishing-to-crates-io.html#contained-item-comments).
