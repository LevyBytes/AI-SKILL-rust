# AVX-512BW: 8-bit and 16-bit integer vectors and wide masks

- Open when vectors of bytes or 16-bit integers move between registers and unaligned memory, whole, masked or narrowed on the way out. [AVX-512BW: loads and stores of 8-bit and 16-bit elements](load-and-store/INDEX.md).
- Open when 8-bit or 16-bit integers are added, subtracted, averaged, summed across a vector, made absolute or compared by absolute difference. [AVX-512BW: addition, subtraction, averages and absolute differences](add-and-subtract/INDEX.md).
- Open when 16-bit integers are multiplied keeping the low or high half, or products of bytes or 16-bit integers are added. [AVX-512BW: multiplication and sums of products](multiply/INDEX.md).
- Open when 8-bit or 16-bit integers are compared into a mask, tested for set bits, or reduced to their minimum or maximum. [AVX-512BW: comparisons, bit tests, minimum and maximum](compare/INDEX.md).
- Open when 16-bit elements are shifted, 128-bit lanes are shifted by bytes, or a vector is folded with bitwise AND or OR. [AVX-512BW: shifts and bitwise reductions](shift-and-logic/INDEX.md).
- Open when bytes are widened to 16-bit integers, or 16-bit integers are narrowed to bytes with truncation or saturation. [AVX-512BW: 8-bit and 16-bit integer conversions](convert/INDEX.md).
- Open when 8-bit or 16-bit elements are packed, interleaved, permuted, blended, copied under a mask or repeated. [AVX-512BW: shuffles, packing, blends and broadcasts](shuffle/INDEX.md).
- Open when 32-bit or 64-bit mask values are combined, tested, shifted, loaded, stored, or converted from and to vectors and integers. [AVX-512BW: operations on `__mmask32` and `__mmask64`](mask-registers/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
