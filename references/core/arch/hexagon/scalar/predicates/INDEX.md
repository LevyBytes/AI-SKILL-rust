# Hexagon scalar: predicate register logic

- Open when joining the outcomes of two compares, with one of them optionally inverted, or inverting one. [Hexagon scalar: logic on two predicates with `and_pp`, `and_pnp`, `or_pp`, `or_pnp`, `xor_pp` and `not_p`](and-pp-or-pp-xor-pp-and-not-p.md).
- Open when one condition must hold together with a pair of others, both or either of them, the last optionally negated. [Hexagon scalar: logic on three predicates, AND first, with `and_and_ppp`, `and_and_ppnp`, `and_or_ppp` and `and_or_ppnp`](and-and-ppp-and-and-or-ppp.md).
- Open when one condition is enough by itself, or else a pair of others is, both or either of them, the last optionally negated. [Hexagon scalar: logic on three predicates, OR first, with `or_and_ppp`, `or_and_ppnp`, `or_or_ppp` and `or_or_ppnp`](or-and-ppp-and-or-or-ppp.md).
- Open when the eight bits of a predicate must be summarized as all true or at least one true. [Hexagon scalar: reducing a predicate with `all8_p` and `any8_p`](all8-and-any8.md).
- Open when a predicate must be duplicated or read into a general register. [Hexagon scalar: copying a predicate with `Q6_p_equals_p` and `Q6_R_equals_p`](equals-p.md).
- Open when the bits of a predicate should become a 64-bit mask. [Hexagon scalar: expanding a predicate into a register pair with `mask_p`](mask-p.md).
- Open when the bits of two predicates should be packed into one general register. [Hexagon scalar: packing two predicates with `vitpack_pp`](vitpack.md).
- Open when two predicates feed the FAST corner test, with the answer or its inverse in a predicate. [Hexagon scalar: corner detection test with `fastcorner9_pp` and `not_fastcorner9_pp`](fastcorner9-and-not-fastcorner9.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
