# AArch64 NEON: loads from memory

- Open when 64 bits of consecutive floats or integers in memory should become a vector. [AArch64 NEON `vld1` for floats, signed and unsigned integers: loading one D register](vld1-floats-and-integers.md).
- Open when 128 bits of consecutive floats or integers in memory should become a vector. [AArch64 NEON `vld1q` for floats, signed and unsigned integers: loading one Q register](vld1q-floats-and-integers.md).
- Open when consecutive polynomials in memory should become a 64- or 128-bit vector. [AArch64 NEON `vld1` and `vld1q` for `p8`, `p16` and `p64`: loading one register](vld1-and-vld1q-polynomials.md).
- Open when consecutive doubles fill several registers without de-interleaving. [AArch64 NEON `vld1_f64_x2` to `x4` and `vld1q_f64_x2` to `x4`: loading two to four registers](vld1-and-vld1q-f64-x2-x3-x4.md).
- Open when one `f64` from memory replaces a single lane and the other stays. [AArch64 NEON `vld1_lane_f64` and `vld1q_lane_f64`: loading one lane](vld1-lane-f64-and-vld1q-lane-f64.md).
- Open when one `f64` in memory should fill every lane of a vector. [AArch64 NEON `vld1_dup_f64` and `vld1q_dup_f64`: load and broadcast](vld1-dup-f64-and-vld1q-dup-f64.md).
- Open when interleaved doubles or 64-bit integers are split into two registers. [AArch64 NEON `vld2_f64`, `vld2q` for `f64`, `s64`, `u64` and `p64`, and `vld2_lane` for these: two-element structures](vld2-and-vld2q-64-bit-structures.md).
- Open when two consecutive bytes, doubles or 64-bit integers go into the same lane of two Q registers. [AArch64 NEON `vld2q_lane` for 8- and 64-bit lanes: one structure into one lane](vld2q-lane-8-and-64-bit.md).
- Open when the two elements of a 64-bit structure should each fill a vector. [AArch64 NEON `vld2_dup_f64` and `vld2q_dup` for `f64`, `s64`, `u64` and `p64`: one pair to all lanes](vld2-dup-f64-and-vld2q-dup-64-bit.md).
- Open when interleaved doubles or 64-bit integers are split into three registers. [AArch64 NEON `vld3_f64`, `vld3q` for `f64`, `s64`, `u64` and `p64`, and `vld3_lane` for these: three-element structures](vld3-and-vld3q-64-bit-structures.md).
- Open when three consecutive bytes, doubles or 64-bit integers go into the same lane of three Q registers. [AArch64 NEON `vld3q_lane` for 8- and 64-bit lanes: one structure into one lane](vld3q-lane-8-and-64-bit.md).
- Open when the three elements of a 64-bit structure should each fill a vector. [AArch64 NEON `vld3_dup_f64` and `vld3q_dup` for `f64`, `s64`, `u64` and `p64`: one triple to all lanes](vld3-dup-f64-and-vld3q-dup-64-bit.md).
- Open when interleaved doubles or 64-bit integers are split into four registers. [AArch64 NEON `vld4_f64`, `vld4q` for `f64`, `s64`, `u64` and `p64`, and `vld4_lane` for these: four-element structures](vld4-and-vld4q-64-bit-structures.md).
- Open when four consecutive bytes, doubles or 64-bit integers go into the same lane of four Q registers. [AArch64 NEON `vld4q_lane` for 8- and 64-bit lanes: one structure into one lane](vld4q-lane-8-and-64-bit.md).
- Open when the four elements of a 64-bit structure should each fill a vector. [AArch64 NEON `vld4_dup_f64` and `vld4q_dup` for `f64`, `s64`, `u64` and `p64`: one group of four to all lanes](vld4-dup-f64-and-vld4q-dup-64-bit.md).
- Open when a 64-bit value is read with acquire ordering into a one-lane vector. [AArch64 NEON `vldap1_lane`: load-acquire (RCpc) into a D register](vldap1-lane-load-acquire.md).
- Open when a 64-bit value is read with acquire ordering into one of two lanes. [AArch64 NEON `vldap1q_lane`: load-acquire (RCpc) into one lane of a Q register](vldap1q-lane-load-acquire.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
