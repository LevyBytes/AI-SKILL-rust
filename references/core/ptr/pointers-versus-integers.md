# `std::ptr`: pointers versus integers

## Pointers Vs Integers

From this discussion, it becomes very clear that a `usize` *cannot* accurately represent a pointer,
and converting from a pointer to a `usize` is generally an operation which *only* extracts the
address. Converting this address back into pointer requires somehow answering the question:
which provenance should the resulting pointer have?

Rust provides two ways of dealing with this situation: *Strict Provenance* and *Exposed Provenance*.

Note that a pointer *can* represent a `usize` (via [`without_provenance`](without-provenance.md#without_provenance)), so the right type to
use in situations where a value is "sometimes a pointer and sometimes a bare `usize`" is a
pointer type.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
