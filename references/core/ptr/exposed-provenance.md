# `std::ptr`: Exposed Provenance

## Exposed Provenance

As discussed above, integer-to-pointer casts are not possible with Strict Provenance APIs.
This is by design: the goal of Strict Provenance is to provide a clear specification that we are
confident can be formalized unambiguously and can be subject to precise formal reasoning.
Integer-to-pointer casts do not (currently) have such a clear specification.

However, there exist situations where integer-to-pointer casts cannot be avoided, or
where avoiding them would require major refactoring. Legacy platform APIs also regularly assume
that `usize` can capture all the information that makes up a pointer.
Bare-metal platforms can also require the synthesis of a pointer "out of thin air" without
anywhere to obtain proper provenance from.

Rust's model for dealing with integer-to-pointer casts is called *Exposed Provenance*. However,
the semantics of Exposed Provenance are on much less solid footing than Strict Provenance, and
at this point it is not yet clear whether a satisfying unambiguous semantics can be defined for
Exposed Provenance. (If that sounds bad, be reassured that other popular languages that provide
integer-to-pointer casts are not faring any better.) Furthermore, Exposed Provenance will not
work (well) with tools like [Miri](https://github.com/rust-lang/miri) and [CHERI](https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/).

Exposed Provenance is provided by the [`expose_provenance`](../primitive-types/pointer-type/address-and-alignment/expose-provenance.md) and [`with_exposed_provenance`](with-exposed-provenance.md#with_exposed_provenance) methods,
which are equivalent to `as` casts between pointers and integers.

- [`expose_provenance`](../primitive-types/pointer-type/address-and-alignment/expose-provenance.md) is a lot like [`addr`](../primitive-types/pointer-type/address-and-alignment/addr.md), but additionally adds the provenance of the
  pointer to a global list of 'exposed' provenances. (This list is purely conceptual, it exists
  for the purpose of specifying Rust but is not materialized in actual executions, except in
  tools like [Miri](https://github.com/rust-lang/miri).)
  Memory which is outside the control of the Rust abstract machine (MMIO registers, for example)
  is always considered to be exposed, so long as this memory is disjoint from memory that will
  be used by the abstract machine such as the stack, heap, and statics.
- [`with_exposed_provenance`](with-exposed-provenance.md#with_exposed_provenance) can be used to construct a pointer with one of these previously
  'exposed' provenances. [`with_exposed_provenance`](with-exposed-provenance.md#with_exposed_provenance) takes only `addr: usize` as arguments, so
  unlike in [`with_addr`](../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) there is no indication of what the correct provenance for the returned
  pointer is -- and that is exactly what makes integer-to-pointer casts so tricky to rigorously
  specify! The compiler will do its best to pick the right provenance for you, but currently we
  cannot provide any guarantees about which provenance the resulting pointer will have. Only one
  thing is clear: if there is *no* previously 'exposed' provenance that justifies the way the
  returned pointer will be used, the program has undefined behavior.

If at all possible, we encourage code to be ported to [Strict Provenance](strict-provenance.md#strict-provenance) APIs, thus avoiding
the need for Exposed Provenance. Maximizing the amount of such code is a major win for avoiding
specification complexity and to facilitate adoption of tools like [CHERI](https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/) and [Miri](https://github.com/rust-lang/miri) that can be
a big help in increasing the confidence in (unsafe) Rust code. However, we acknowledge that this
is not always possible, and offer Exposed Provenance as a way to explicit "opt out" of the
well-defined semantics of Strict Provenance, and "opt in" to the unclear semantics of
integer-to-pointer casts.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
