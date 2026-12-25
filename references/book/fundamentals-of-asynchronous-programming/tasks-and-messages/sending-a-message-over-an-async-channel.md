# Sending Data Between Two Tasks Using Message Passing: Sending a message over an async channel

Sharing data between futures will also be familiar: we’ll use message passing
again, but this time with async versions of the types and functions. We’ll take
a slightly different path than we did in the [“Transfer Data Between Threads
with Message Passing”](../../fearless-concurrency/creating-a-channel-and-sending-from-a-thread.md) section in
Chapter 16 to illustrate some of the key differences between thread-based and
futures-based concurrency. In Listing 17-9, we’ll begin with just a single
async block - _not_ spawning a separate task as we spawned a separate thread.

Filename: src/main.rs

```rust
# extern crate trpl; // required for mdbook test
#
# fn main() {
#     trpl::block_on(async {
        let (tx, mut rx) = trpl::channel();

        let val = String::from("hi");
        tx.send(val).unwrap();

        let received = rx.recv().await.unwrap();
        println!("received '{received}'");
#     });
# }
```

Listing 17-9: Creating an async channel and assigning the two halves to `tx` and `rx`

Here, we use `trpl::channel`, an async version of the multiple-producer,
single-consumer channel API we used with threads back in Chapter 16. The async
version of the API is only a little different from the thread-based version: it
uses a mutable rather than an immutable receiver `rx`, and its `recv` method
produces a future we need to await rather than producing the value directly.
Now we can send messages from the sender to the receiver. Notice that we don’t
have to spawn a separate thread or even a task; we merely need to await the
`rx.recv` call.

The synchronous `Receiver::recv` method in `std::mpsc::channel` blocks until it
receives a message. The `trpl::Receiver::recv` method does not, because it is
async. Instead of blocking, it hands control back to the runtime until either a
message is received or the send side of the channel closes. By contrast, we
don’t await the `send` call, because it doesn’t block. It doesn’t need to,
because the channel we’re sending it into is unbounded.

> Note: Because all of this async code runs in an async block in a
> `trpl::block_on` call, everything within it can avoid blocking. However, the
> code _outside_ it will block on the `block_on` function returning. That’s the
> whole point of the `trpl::block_on` function: it lets you _choose_ where to
> block on some set of async code, and thus where to transition between sync
> and async code.

Notice two things about this example. First, the message will arrive right
away. Second, although we use a future here, there’s no concurrency yet.
Everything in the listing happens in sequence, just as it would if there were
no futures involved.

Let’s address the first part by sending a series of messages and sleeping in
between them, as shown in Listing 17-10.

Source: [`ch17-02`](https://doc.rust-lang.org/1.100.1/book/ch17-02-concurrency-with-async.html#sending-data-between-two-tasks-using-message-passing).
