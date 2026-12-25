# `while let` Conditional Loops

Similar in construction to `if let`, the `while let` conditional loop allows a
`while` loop to run for as long as a pattern continues to match. In Listing
19-4, we show a `while let` loop that waits on messages sent between threads,
but in this case checking a `Result` instead of an `Option`.

```rust
# fn main() {
    let (tx, rx) = std::sync::mpsc::channel();
    std::thread::spawn(move || {
        for val in [1, 2, 3] {
            tx.send(val).unwrap();
        }
    });

    while let Ok(value) = rx.recv() {
        println!("{value}");
    }
# }
```

Listing 19-4: Using a `while let` loop to print values for as long as `rx.recv()` returns `Ok`

This example prints `1`, `2`, and then `3`. The `recv` method takes the first
message out of the receiver side of the channel and returns an `Ok(value)`. When
we first saw `recv` back in Chapter 16, we unwrapped the error directly, or
we interacted with it as an iterator using a `for` loop. As Listing 19-4 shows,
though, we can also use `while let`, because the `recv` method returns an `Ok`
each time a message arrives, as long as the sender exists, and then produces an
`Err` once the sender side disconnects.

Source: [`ch19-01`](https://doc.rust-lang.org/1.100.1/book/ch19-01-all-the-places-for-patterns.html#while-let-conditional-loops).
