# Bit manipulation intrinsics

- Open when the intrinsic behind `count_ones`, `swap_bytes` or `reverse_bits` is wanted. [Counting set bits with `ctpop`, reversing bytes and bits with `bswap` and `bitreverse`](ctpop-bswap-and-bitreverse.md).
- Open when the unset high bits of an integer are counted, and the input may or may not be zero. [Counting leading zeros: `ctlz` and `ctlz_nonzero`](ctlz-and-ctlz-nonzero.md).
- Open when the unset low bits of an integer are counted, and the input may or may not be zero. [Counting trailing zeros: `cttz` and `cttz_nonzero`](cttz-and-cttz-nonzero.md).
- Open when two integers are concatenated and shifted, merged without a common bit, or multiplied without carries. [Combining two values: `unchecked_funnel_shl`, `unchecked_funnel_shr`, `disjoint_bitor` and `carryless_mul`](funnel-shifts-and-merging.md).
- Open when the shift amount is known to be smaller than the bit width, or when bits pushed out at one end must return at the other. [Shifts and rotation: `unchecked_shl`, `unchecked_shr`, `rotate_left` and `rotate_right`](unchecked-shifts-and-rotation.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
