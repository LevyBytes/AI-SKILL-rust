# Destructuring pointers/ref in `match`

For pointers, a distinction needs to be made between destructuring
and dereferencing as they are different concepts which are used
differently from languages like C/C++.

* Dereferencing uses `*`
* Destructuring uses `&`, `ref`, and `ref mut`

The full example is in [destructuring-pointers-and-ref-example.rs](../../../assets/by-example/destructuring-pointers-and-ref-example.rs), 50 lines. It is marked `editable` upstream.

## See also:

[The ref pattern](../scoping-rules/the-ref-pattern.md)

Source: [`destructure_pointers`](https://doc.rust-lang.org/1.100.1/rust-by-example/flow_control/match/destructuring/destructure_pointers.html).
