# Primitive type `f32`: which NaN bit patterns float operations return

## NaN bit patterns

This section defines the possible NaN bit patterns returned by floating-point operations.

The bit pattern of a floating-point NaN value is defined by:

- a sign bit.
- a quiet/signaling bit. Rust assumes that the quiet/signaling bit being set to `1` indicates a
  quiet NaN (QNaN), and a value of `0` indicates a signaling NaN (SNaN). In the following we
  will hence just call it the "quiet bit".
- a payload, which makes up the rest of the significand (i.e., the mantissa) except for the
  quiet bit.

The rules for NaN values differ between *arithmetic* and *non-arithmetic* (or "bitwise")
operations. The non-arithmetic operations are unary `-`, `abs`, `copysign`, `signum`,
`{to,from}_bits`, `{to,from}_{be,le,ne}_bytes` and `is_sign_{positive,negative}`. These
operations are guaranteed to exactly preserve the bit pattern of their input except for possibly
changing the sign bit.

The following rules apply when a NaN value is returned from an arithmetic operation:

- The result has a non-deterministic sign.
- The quiet bit and payload are non-deterministically chosen from
  the following set of options:

  - **Preferred NaN**: The quiet bit is set and the payload is all-zero.
  - **Quieting NaN propagation**: The quiet bit is set and the payload is copied from any input
    operand that is a NaN. If the inputs and outputs do not have the same payload size (i.e., for
    `as` casts), then
    - If the output is smaller than the input, low-order bits of the payload get dropped.
    - If the output is larger than the input, the payload gets filled up with 0s in the low-order
      bits.
  - **Unchanged NaN propagation**: The quiet bit and payload are copied from any input operand
    that is a NaN. If the inputs and outputs do not have the same size (i.e., for `as` casts), the
    same rules as for "quieting NaN propagation" apply, with one caveat: if the output is smaller
    than the input, dropping the low-order bits may result in a payload of 0; a payload of 0 is not
    possible with a signaling NaN (the all-0 significand encodes an infinity) so unchanged NaN
    propagation cannot occur with some inputs.
  - **Target-specific NaN**: The quiet bit is set and the payload is picked from a target-specific
    set of "extra" possible NaN payloads. The set can depend on the input operand values.
    See the table below for the concrete NaNs this set contains on various targets.

In particular, if all input NaNs are quiet (or if there are no input NaNs), then the output NaN
is definitely quiet. Signaling NaN outputs can only occur if they are provided as an input
value. Similarly, if all input NaNs are preferred (or if there are no input NaNs) and the target
does not have any "extra" NaN payloads, then the output NaN is guaranteed to be preferred.

The non-deterministic choice happens when the operation is executed; i.e., the result of a
NaN-producing floating-point operation is a stable bit pattern (looking at these bits multiple
times will yield consistent results), but running the same operation twice with the same inputs
can produce different results.

These guarantees are neither stronger nor weaker than those of IEEE 754: IEEE 754 guarantees
that an operation never returns a signaling NaN, whereas it is possible for operations like
`SNAN * 1.0` to return a signaling NaN in Rust. Conversely, IEEE 754 makes no statement at all
about which quiet NaN is returned, whereas Rust restricts the set of possible results to the
ones listed above.

Unless noted otherwise, the same rules also apply to NaNs returned by other library functions
(e.g. `min`, `minimum`, `max`, `maximum`); other aspects of their semantics and which IEEE 754
operation they correspond to are documented with the respective functions.

When an arithmetic floating-point operation is executed in `const` context, the same rules
apply: no guarantee is made about which of the NaN bit patterns described above will be
returned. The result does not have to match what happens when executing the same code at
runtime, and the result can vary depending on factors such as compiler version and flags.

#### Target-specific "extra" NaN values

| `target_arch` | Extra payloads possible on this platform |
|---------------|------------------------------------------|
| `aarch64`, `arm`, `arm64ec`, `loongarch64`, `powerpc` (except when `target_abi = "spe"`), `powerpc64`, `riscv32`, `riscv64`, `s390x`, `x86`, `x86_64` | None |
| `nvptx64` | All payloads |
| `sparc`, `sparc64` | The all-one payload |
| `wasm32`, `wasm64` | If all input NaNs are quiet with all-zero payload: None.  Otherwise: all payloads. |

For targets not in this table, all payloads are possible.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1354).
