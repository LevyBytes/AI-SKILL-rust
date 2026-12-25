# AArch64 NEON: stores to memory

- Open when a 64-bit vector of floats or integers must be written to memory. [AArch64 NEON `vst1` for floats, signed and unsigned integers: storing one D register](vst1-floats-and-integers.md).
- Open when a 128-bit vector of floats or integers must be written to memory. [AArch64 NEON `vst1q` for floats, signed and unsigned integers: storing one Q register](vst1q-floats-and-integers.md).
- Open when a 64- or 128-bit vector of polynomials must be written to memory. [AArch64 NEON `vst1` and `vst1q` for `p8`, `p16` and `p64`: storing one register](vst1-and-vst1q-polynomials.md).
- Open when two to four registers of doubles are written in a row without interleaving, or one lane is written alone. [AArch64 NEON `vst1_f64_x2` to `x4`, `vst1_lane_f64` and their `vst1q` forms: storing doubles](vst1-and-vst1q-f64-x2-x3-x4-and-lane.md).
- Open when two one-lane vectors are written as a pair. [AArch64 NEON `vst2_f64` and `vst2_lane` for `f64`, `s64`, `u64` and `p64`: two-element structures from D registers](vst2-f64-and-lane-64-bit.md).
- Open when doubles or 64-bit integers are interleaved into pairs, or one pair of bytes is written. [AArch64 NEON `vst2q` for `f64`, `s64`, `u64` and `p64`, and `vst2q_lane` for 8- and 64-bit lanes: two-element structures from Q registers](vst2q-64-bit-and-lane-8-and-64-bit.md).
- Open when three one-lane vectors are written as a triple. [AArch64 NEON `vst3_f64` and `vst3_lane` for `f64`, `s64`, `u64` and `p64`: three-element structures from D registers](vst3-f64-and-lane-64-bit.md).
- Open when doubles or 64-bit integers are interleaved into triples, or one RGB pixel is written. [AArch64 NEON `vst3q` for `f64`, `s64`, `u64` and `p64`, and `vst3q_lane` for 8- and 64-bit lanes: three-element structures from Q registers](vst3q-64-bit-and-lane-8-and-64-bit.md).
- Open when four one-lane vectors are written as a group. [AArch64 NEON `vst4_f64` and `vst4_lane` for `f64`, `s64`, `u64` and `p64`: four-element structures from D registers](vst4-f64-and-lane-64-bit.md).
- Open when doubles or 64-bit integers are interleaved into groups of four, or one RGBA pixel is written. [AArch64 NEON `vst4q` for `f64`, `s64`, `u64` and `p64`, and `vst4q_lane` for 8- and 64-bit lanes: four-element structures from Q registers](vst4q-64-bit-and-lane-8-and-64-bit.md).
- Open when one 64-bit lane must be written to memory with release ordering. [AArch64 NEON `vstl1_lane` and `vstl1q_lane`: store-release of one 64-bit lane](vstl1-and-vstl1q-lane-store-release.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
