# Aliasing of references

Data can be immutably borrowed any number of times, but while immutably
borrowed, the original data can't be mutably borrowed. On the other hand, only
*one* mutable borrow is allowed at a time. The original data can be borrowed
again only *after* the mutable reference has been used for the last time.

The full example is in [aliasing-example.rs](../../../assets/by-example/aliasing-example.rs), 49 lines. It is marked `editable` upstream.

Source: [`alias`](https://doc.rust-lang.org/1.100.1/rust-by-example/scope/borrow/alias.html).
