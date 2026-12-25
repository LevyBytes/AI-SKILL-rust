# Hexagon scalar: conversions, extension, saturation and rounding

- Open when widening a byte or halfword to a 32-bit register, or a word to a register pair. [Hexagon scalar: sign and zero extension with `sxtb`, `sxth`, `sxtw`, `zxtb` and `zxth`](sxtb-sxth-sxtw-zxtb-and-zxth.md).
- Open when a pair must be clamped to a word, or a word to a signed or unsigned byte or halfword. [Hexagon scalar: saturating a register with `sat`, `satb`, `sath`, `satub` and `satuh`](sat-satb-sath-satub-and-satuh.md).
- Open when a word, or each word of a pair, must be limited to a range given by a 5-bit immediate on V67 with the audio feature. [Hexagon scalar: clipping to a range with `clip` and `vclip`](clip-and-vclip.md).
- Open when rounding a register by an amount in an immediate or another register, rounding a pair to a saturated word, or using the `cround` form, which needs V67 with the audio feature. [Hexagon scalar: rounding with `round` and `cround`](round-and-cround.md).
- Open when the byte or halfword lanes of a register should widen to fill a register pair. [Hexagon scalar: packed sign and zero extension with `vsxtbh`, `vsxthw`, `vzxtbh` and `vzxthw`](vsxtbh-vsxthw-vzxtbh-and-vzxthw.md).
- Open when halfword lanes should clamp to signed or unsigned bytes, or word lanes to signed or unsigned halfwords. [Hexagon scalar: packed saturation with `vsathb`, `vsathub`, `vsatwh` and `vsatwuh`](vsathb-vsathub-vsatwh-and-vsatwuh.md).
- Open when narrowing halfwords to bytes or words to halfwords by keeping the even (`e`) or odd (`o`) parts, without saturation. [Hexagon scalar: packed truncation with `vtrunehb`, `vtrunohb`, `vtrunewh` and `vtrunowh`](vtrunehb-vtrunohb-vtrunewh-and-vtrunowh.md).
- Open when the two words of a pair should be rounded into one 32-bit register, optionally saturated. [Hexagon scalar: rounding packed words to halfwords with `vrndwh`](vrndwh.md).
- Open when a single-precision value becomes a signed or unsigned 32- or 64-bit integer, with or without the `chop` form. [Hexagon scalar: `f32` to integers with `convert_sf2w`, `convert_sf2uw`, `convert_sf2d` and `convert_sf2ud`](convert-sf-to-integers.md).
- Open when a double-precision value becomes a signed or unsigned 32- or 64-bit integer, with or without the `chop` form. [Hexagon scalar: `f64` to integers with `convert_df2w`, `convert_df2uw`, `convert_df2d` and `convert_df2ud`](convert-df-to-integers.md).
- Open when a signed or unsigned 32- or 64-bit integer becomes a single-precision value. [Hexagon scalar: integers to `f32` with `convert_w2sf`, `convert_uw2sf`, `convert_d2sf` and `convert_ud2sf`](convert-integers-to-sf.md).
- Open when a signed or unsigned 32- or 64-bit integer becomes a double-precision value. [Hexagon scalar: integers to `f64` with `convert_w2df`, `convert_uw2df`, `convert_d2df` and `convert_ud2df`](convert-integers-to-df.md).
- Open when widening a single-precision value to double, or narrowing a double to single. [Hexagon scalar: between `f32` and `f64` with `convert_sf2df` and `convert_df2sf`](convert-sf2df-and-convert-df2sf.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
