# Why split mutable borrows stay sound

All of these are completely safe and work on stable Rust! This ultimately
falls out of the simple struct case we saw before: Rust understands that you
can safely split a mutable reference into subfields. We can then encode
permanently consuming a reference via Options (or in the case of slices,
replacing with an empty slice).

Source: [`borrow-splitting`](https://doc.rust-lang.org/1.100.1/nomicon/borrow-splitting.html).
