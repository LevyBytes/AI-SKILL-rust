# LASX integer arithmetic

- Open when packed integers are summed with wraparound, with another vector or with one small unsigned constant. [LASX integer add: `lasx_xvadd` and `lasx_xvaddi`](xvadd-and-xvaddi.md).
- Open when one vector of integers, or one small unsigned constant, is taken from every lane with wraparound. [LASX integer subtract: `lasx_xvsub` and `lasx_xvsubi`](xvsub-and-xvsubi.md).
- Open when each quadword holds one large integer. [LASX 128-bit integer add and subtract: `lasx_xvadd_q` and `lasx_xvsub_q`](xvadd-q-and-xvsub-q.md).
- Open when every packed integer must change its sign. [LASX integer negate: `lasx_xvneg`](xvneg-integer-negate.md).
- Open when signed or unsigned integer sums must clamp at the limits of the lane rather than wrap. [LASX saturating add: `lasx_xvsadd`](xvsadd-saturating-add.md).
- Open when signed or unsigned integer differences must clamp at the limits of the lane rather than wrap. [LASX saturating subtract: `lasx_xvssub`](xvssub-saturating-subtract.md).
- Open when the magnitudes of two signed integer vectors are summed lane by lane. [LASX add of absolute values: `lasx_xvadda`](xvadda-add-absolute-values.md).
- Open when the distance between corresponding signed or unsigned integers of two vectors is needed. [LASX absolute difference: `lasx_xvabsd`](xvabsd-absolute-difference.md).
- Open when the midpoint of two signed or unsigned integer lanes is needed, with or without rounding. [LASX integer averages: `lasx_xvavg` and `lasx_xvavgr`](xvavg-and-xvavgr.md).
- Open when the larger of two integer lanes is kept, or lanes need a constant lower bound. [LASX integer maximum: `lasx_xvmax` and `lasx_xvmaxi`](xvmax-and-xvmaxi.md).
- Open when the smaller of two integer lanes is kept, or lanes need a constant upper bound. [LASX integer minimum: `lasx_xvmin` and `lasx_xvmini`](xvmin-and-xvmini.md).
- Open when integer lanes are multiplied at their own width and the code wants the lower or the upper bits of each product. [LASX integer multiply, low and high half: `lasx_xvmul` and `lasx_xvmuh`](xvmul-and-xvmuh.md).
- Open when products of integer lanes are added to, or taken from, an accumulator of the same width. [LASX integer multiply-accumulate: `lasx_xvmadd` and `lasx_xvmsub`](xvmadd-and-xvmsub.md).
- Open when signed or unsigned lanes are divided and the quotient or what is left over is needed. [LASX integer division and remainder: `lasx_xvdiv` and `lasx_xvmod`](xvdiv-and-xvmod.md).
- Open when signed or unsigned integer lanes must clamp to a range that an immediate sets. [LASX saturation with an immediate: `lasx_xvsat`](xvsat-saturate-by-immediate.md).
- Open when the signs of one integer vector must act on the lanes of another. [LASX integer sign operation: `lasx_xvsigncov`](xvsigncov-apply-signs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
