# LSX integer arithmetic

- Open when packed integers are summed with wraparound, with another vector or with one small unsigned constant. [LSX integer add: `lsx_vadd` and `lsx_vaddi`](vadd-and-vaddi.md).
- Open when one vector of integers, or one small unsigned constant, is taken from every lane with wraparound. [LSX integer subtract: `lsx_vsub` and `lsx_vsubi`](vsub-and-vsubi.md).
- Open when each quadword holds one large integer. [LSX 128-bit integer add and subtract: `lsx_vadd_q` and `lsx_vsub_q`](vadd-q-and-vsub-q.md).
- Open when every packed integer must change its sign. [LSX integer negate: `lsx_vneg`](vneg-integer-negate.md).
- Open when signed or unsigned integer sums must clamp at the limits of the lane rather than wrap. [LSX saturating add: `lsx_vsadd`](vsadd-saturating-add.md).
- Open when signed or unsigned integer differences must clamp at the limits of the lane rather than wrap. [LSX saturating subtract: `lsx_vssub`](vssub-saturating-subtract.md).
- Open when the magnitudes of two signed integer vectors are summed lane by lane. [LSX add of absolute values: `lsx_vadda`](vadda-add-absolute-values.md).
- Open when the distance between corresponding signed or unsigned integers of two vectors is needed. [LSX absolute difference: `lsx_vabsd`](vabsd-absolute-difference.md).
- Open when the midpoint of two signed or unsigned integer lanes is needed, with or without rounding. [LSX integer averages: `lsx_vavg` and `lsx_vavgr`](vavg-and-vavgr.md).
- Open when the larger of two integer lanes is kept, or lanes need a constant lower bound. [LSX integer maximum: `lsx_vmax` and `lsx_vmaxi`](vmax-and-vmaxi.md).
- Open when the smaller of two integer lanes is kept, or lanes need a constant upper bound. [LSX integer minimum: `lsx_vmin` and `lsx_vmini`](vmin-and-vmini.md).
- Open when integer lanes are multiplied at their own width and the code wants the lower or the upper bits of each product. [LSX integer multiply, low and high half: `lsx_vmul` and `lsx_vmuh`](vmul-and-vmuh.md).
- Open when products of integer lanes are added to, or taken from, an accumulator of the same width. [LSX integer multiply-accumulate: `lsx_vmadd` and `lsx_vmsub`](vmadd-and-vmsub.md).
- Open when signed or unsigned lanes are divided and the quotient or what is left over is needed. [LSX integer division and remainder: `lsx_vdiv` and `lsx_vmod`](vdiv-and-vmod.md).
- Open when signed or unsigned integer lanes must clamp to a range that an immediate sets. [LSX saturation with an immediate: `lsx_vsat`](vsat-saturate-by-immediate.md).
- Open when the signs of one integer vector must act on the lanes of another. [LSX integer sign operation: `lsx_vsigncov`](vsigncov-apply-signs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
