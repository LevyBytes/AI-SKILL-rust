# Moving Ownership Into an Async Block with `async move`

The program still never exits, though, because of the way the `while let` loop
interacts with `trpl::join`:

- The future returned from `trpl::join` completes only once _both_ futures
  passed to it have completed.
- The `tx_fut` future completes once it finishes sleeping after sending the last
  message in `vals`.
- The `rx_fut` future won’t complete until the `while let` loop ends.
- The `while let` loop won’t end until awaiting `rx.recv` produces `None`.
- Awaiting `rx.recv` will return `None` only once the other end of the channel
  is closed.
- The channel will close only if we call `rx.close` or when the sender side,
  `tx`, is dropped.
- We don’t call `rx.close` anywhere, and `tx` won’t be dropped until the
  outermost async block passed to `trpl::block_on` ends.
- The block can’t end because it is blocked on `trpl::join` completing, which
  takes us back to the top of this list.

Right now, the async block where we send the messages only _borrows_ `tx`
because sending a message doesn’t require ownership, but if we could _move_
`tx` into that async block, it would be dropped once that block ends. In the
[“Capturing References or Moving Ownership”](../../functional-language-features-iterators/closures-that-borrow-immutably-or-mutably.md)
section in Chapter 13, you learned how to use the `move` keyword with closures,
and, as discussed in the [“Using `move` Closures with
Threads”](../../fearless-concurrency/a-spawned-thread-that-borrows-a-vector.md) section in Chapter 16, we often need to
move data into closures when working with threads. The same basic dynamics
apply to async blocks, so the `move` keyword works with async blocks just as it
does with closures.

In Listing 17-12, we change the block used to send messages from `async` to
`async move`.

Filename: src/main.rs

```rust
# extern crate trpl; // required for mdbook test
#
# use std::time::Duration;
#
# fn main() {
#     trpl::block_on(async {
        let (tx, mut rx) = trpl::channel();

        let tx_fut = async move {
            // --snip--
#             let vals = vec![
#                 String::from("hi"),
#                 String::from("from"),
#                 String::from("the"),
#                 String::from("future"),
#             ];
#
#             for val in vals {
#                 tx.send(val).unwrap();
#                 trpl::sleep(Duration::from_millis(500)).await;
#             }
#         };
#
#         let rx_fut = async {
#             while let Some(value) = rx.recv().await {
#                 println!("received '{value}'");
#             }
#         };
#
#         trpl::join(tx_fut, rx_fut).await;
#     });
# }
```

Listing 17-12: A revision of the code from Listing 17-11 that correctly shuts down when complete

When we run _this_ version of the code, it shuts down gracefully after the last
message is sent and received. Next, let’s see what would need to change to send
data from more than one future.

Source: [`ch17-02`](https://doc.rust-lang.org/1.100.1/book/ch17-02-concurrency-with-async.html#moving-ownership-into-an-async-block).
