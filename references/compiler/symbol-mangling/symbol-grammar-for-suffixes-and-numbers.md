# Symbol grammar for suffixes and numbers

> [vendor-specific-suffix](vendor-specific-suffix.md#vendor-specific-suffix) → (`.` | `$`) *[suffix](vendor-specific-suffix.md#vendor-specific-suffix)* \
> [suffix](vendor-specific-suffix.md#vendor-specific-suffix) → {*byte*}
>
> [decimal-number](decimal-and-base-62-numbers.md#common-rules) → \
>       `0` \
>    | *[non-zero-digit](decimal-and-base-62-numbers.md#common-rules)* {*[digit](decimal-and-base-62-numbers.md#common-rules)*}
>
> [base-62-number](decimal-and-base-62-numbers.md#base-62-number) → { *[digit](decimal-and-base-62-numbers.md#common-rules)* | *[lower](decimal-and-base-62-numbers.md#common-rules)* | *[upper](decimal-and-base-62-numbers.md#common-rules)* } `_`
>
> [non-zero-digit](decimal-and-base-62-numbers.md#common-rules) → `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` \
> [digit](decimal-and-base-62-numbers.md#common-rules) → `0` | *[non-zero-digit](decimal-and-base-62-numbers.md#common-rules)* \
> [lower](decimal-and-base-62-numbers.md#common-rules) → `a` |`b` |`c` |`d` |`e` |`f` |`g` |`h` |`i` |`j` |`k` |`l` |`m` |`n` |`o` |`p` |`q` |`r` |`s` |`t` |`u` |`v` |`w` |`x` |`y` |`z` \
> [upper](decimal-and-base-62-numbers.md#common-rules) → `A` | `B` | `C` | `D` | `E` | `F` | `G` | `H` | `I` | `J` | `K` | `L` | `M` | `N` | `O` | `P` | `Q` | `R` | `S` | `T` | `U` | `V` | `W` | `X` | `Y` | `Z`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#symbol-grammar-summary).
