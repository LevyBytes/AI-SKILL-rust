# Importing `StreamExt` to call `next`

As this output explains, the reason for the compiler error is that we need the
right trait in scope to be able to use the `next` method. Given our discussion
so far, you might reasonably expect that trait to be `Stream`, but it’s
actually `StreamExt`. Short for _extension_, `Ext` is a common pattern in the
Rust community for extending one trait with another.

The `Stream` trait defines a low-level interface that effectively combines the
`Iterator` and `Future` traits. `StreamExt` supplies a higher-level set of APIs
on top of `Stream`, including the `next` method as well as other utility
methods similar to those provided by the `Iterator` trait. `Stream` and
`StreamExt` are not yet part of Rust’s standard library, but most ecosystem
crates use similar definitions.

The fix to the compiler error is to add a `use` statement for
`trpl::StreamExt`, as in Listing 17-22.

Filename: src/main.rs

```rust
# extern crate trpl; // required for mdbook test
#
use trpl::StreamExt;

fn main() {
    trpl::block_on(async {
        let values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
        // --snip--
#         let iter = values.iter().map(|n| n * 2);
#         let mut stream = trpl::stream_from_iter(iter);
#
#         while let Some(value) = stream.next().await {
#             println!("The value was: {value}");
#         }
#     });
# }
```

Listing 17-22: Successfully using an iterator as the basis for a stream

With all those pieces put together, this code works the way we want! What’s
more, now that we have `StreamExt` in scope, we can use all of its utility
methods, just as with iterators.

Source: [`ch17-04`](https://doc.rust-lang.org/1.100.1/book/ch17-04-streams.html).
