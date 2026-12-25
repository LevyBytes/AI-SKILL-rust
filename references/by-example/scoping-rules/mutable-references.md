# Mutability of references: `&mut T` and `&T`

Mutable data can be mutably borrowed using `&mut T`. This is called
a *mutable reference* and gives read/write access to the borrower.
In contrast, `&T` borrows the data via an immutable reference, and
the borrower can read the data but not modify it:

The full example is in [mutable-references-example.rs](../../../assets/by-example/mutable-references-example.rs), 45 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

## See also:

[`static`](static-reference-lifetime.md)

Source: [`mut`](https://doc.rust-lang.org/1.100.1/rust-by-example/scope/borrow/mut.html).
