# SVE: vector length, active lanes and saturating counters

- Open when SVE code sizes a loop step by the hardware vector length in 8, 16, 32 or 64-bit elements. [SVE: lanes per vector with `svcntb`, `svcnth`, `svcntw` and `svcntd`](svcntb-svcnth-svcntw-svcntd.md).
- Open when SVE code asks how many elements an `svpattern` selects in the current vector length. [SVE: lanes covered by a pattern with `svcntb_pat`, `svcnth_pat`, `svcntw_pat` and `svcntd_pat`](svcntb-svcnth-svcntw-svcntd-pat.md).
- Open when SVE code holds a vector and needs its element count without naming the width. [SVE: the lane count of a vector value with `svlen`](svlen.md).
- Open when SVE code needs the number of true lanes in a `b8`, `b16`, `b32` or `b64` predicate, as after a filter. [SVE: counting active lanes with `svcntp`](svcntp.md).
- Open when SVE code advances an integer counter by the vector length in bytes and must not wrap. [SVE: saturating increments by byte lanes with `svqincb` and `svqincb_pat`](svqincb-svqincb-pat.md).
- Open when SVE code advances a counter, or a vector of 16-bit counters, by the number of 16-bit lanes. [SVE: saturating increments by halfword lanes with `svqinch` and `svqinch_pat`](svqinch-svqinch-pat.md).
- Open when SVE code advances a counter, or a vector of 32-bit counters, by the number of 32-bit lanes. [SVE: saturating increments by word lanes with `svqincw` and `svqincw_pat`](svqincw-svqincw-pat.md).
- Open when SVE code advances a counter, or a vector of 64-bit counters, by the number of 64-bit lanes. [SVE: saturating increments by doubleword lanes with `svqincd` and `svqincd_pat`](svqincd-svqincd-pat.md).
- Open when SVE code moves an `i32` or `i64` position, or every `s16`, `s32` or `s64` lane, forward by the number of true predicate lanes. [SVE: saturating increments of signed counters by active lanes with `svqincp`](svqincp-signed.md).
- Open when SVE code moves a `u32` or `u64` position, or every `u16`, `u32` or `u64` lane, forward by the number of true predicate lanes. [SVE: saturating increments of unsigned counters by active lanes with `svqincp`](svqincp-unsigned.md).
- Open when SVE code lowers a remaining length by the vector length in bytes and must stop at the type's minimum. [SVE: saturating decrements by byte lanes with `svqdecb` and `svqdecb_pat`](svqdecb-svqdecb-pat.md).
- Open when SVE code lowers a counter, or a vector of 16-bit counters, by the number of 16-bit lanes. [SVE: saturating decrements by halfword lanes with `svqdech` and `svqdech_pat`](svqdech-svqdech-pat.md).
- Open when SVE code lowers a counter, or a vector of 32-bit counters, by the number of 32-bit lanes. [SVE: saturating decrements by word lanes with `svqdecw` and `svqdecw_pat`](svqdecw-svqdecw-pat.md).
- Open when SVE code lowers a counter, or a vector of 64-bit counters, by the number of 64-bit lanes. [SVE: saturating decrements by doubleword lanes with `svqdecd` and `svqdecd_pat`](svqdecd-svqdecd-pat.md).
- Open when SVE code moves an `i32` or `i64` position, or every `s16`, `s32` or `s64` lane, back by the number of true predicate lanes. [SVE: saturating decrements of signed counters by active lanes with `svqdecp`](svqdecp-signed.md).
- Open when SVE code moves a `u32` or `u64` position, or every `u16`, `u32` or `u64` lane, back by the number of true predicate lanes. [SVE: saturating decrements of unsigned counters by active lanes with `svqdecp`](svqdecp-unsigned.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
