# `is_riscv_feature_detected!`: ratified unprivileged extensions

## Unprivileged Specification

The supported ratified RISC-V instruction sets are as follows (OS
columns denote runtime feature detection support with or without the
minimum supported version):

| Literal    | Base    | Linux      |
|:---------- |:------- |:---------- |
| `"rv32e"`  | RV32E   | No         |
| `"rv32i"`  | RV32I   | Yes [^ima] |
| `"rv64i"`  | RV64I   | Yes [^ima] |

| Literal         | Extension   | Linux               |
|:--------------- |:----------- |:------------------- |
| `"a"`           | A           | Yes [^ima]          |
| `"b"`           | B           | 6.5                 |
| `"c"`           | C           | Yes                 |
| `"d"`           | D           | Yes                 |
| `"f"`           | F           | Yes                 |
| `"m"`           | M           | Yes [^ima]          |
| `"q"`           | Q           | No                  |
| `"v"`           | V           | 6.5                 |
| `"zaamo"`       | Zaamo       | 6.15 [^ima] [^dep]  |
| `"zabha"`       | Zabha       | 6.16                |
| `"zacas"`       | Zacas       | 6.8                 |
| `"zalrsc"`      | Zalrsc      | 6.15 [^ima] [^dep]  |
| `"zawrs"`       | Zawrs       | 6.11                |
| `"zba"`         | Zba         | 6.5                 |
| `"zbb"`         | Zbb         | 6.5                 |
| `"zbc"`         | Zbc         | 6.8                 |
| `"zbkb"`        | Zbkb        | 6.8                 |
| `"zbkc"`        | Zbkc        | 6.8                 |
| `"zbkx"`        | Zbkx        | 6.8                 |
| `"zbs"`         | Zbs         | 6.5                 |
| `"zca"`         | Zca         | 6.11 [^dep]         |
| `"zcb"`         | Zcb         | 6.11                |
| `"zcd"`         | Zcd         | 6.11 [^dep]         |
| `"zcf"`         | Zcf         | 6.11 [^dep]         |
| `"zcmop"`       | Zcmop       | 6.11                |
| `"zdinx"`       | Zdinx       | No                  |
| `"zfa"`         | Zfa         | 6.8                 |
| `"zfbfmin"`     | Zfbfmin     | 6.15                |
| `"zfh"`         | Zfh         | 6.8                 |
| `"zfhmin"`      | Zfhmin      | 6.8                 |
| `"zfinx"`       | Zfinx       | No                  |
| `"zhinx"`       | Zhinx       | No                  |
| `"zhinxmin"`    | Zhinxmin    | No                  |
| `"zicbom"`      | Zicbom      | 6.15                |
| `"zicboz"`      | Zicboz      | 6.7                 |
| `"zicntr"`      | Zicntr      | 6.15 [^ima] [^cntr] |
| `"zicond"`      | Zicond      | 6.8                 |
| `"zicsr"`       | Zicsr       | No [^ima] [^dep]    |
| `"zifencei"`    | Zifencei    | No [^ima]           |
| `"zihintntl"`   | Zihintntl   | 6.8                 |
| `"zihintpause"` | Zihintpause | 6.10                |
| `"zihpm"`       | Zihpm       | 6.15 [^cntr]        |
| `"zimop"`       | Zimop       | 6.11                |
| `"zk"`          | Zk          | No [^zkr]           |
| `"zkn"`         | Zkn         | 6.8                 |
| `"zknd"`        | Zknd        | 6.8                 |
| `"zkne"`        | Zkne        | 6.8                 |
| `"zknh"`        | Zknh        | 6.8                 |
| `"zkr"`         | Zkr         | No [^zkr]           |
| `"zks"`         | Zks         | 6.8                 |
| `"zksed"`       | Zksed       | 6.8                 |
| `"zksh"`        | Zksh        | 6.8                 |
| `"zkt"`         | Zkt         | 6.8                 |
| `"zmmul"`       | Zmmul       | No [^ima] [^dep]    |
| `"ztso"`        | Ztso        | 6.8                 |
| `"zvbb"`        | Zvbb        | 6.8                 |
| `"zvbc"`        | Zvbc        | 6.8                 |
| `"zve32f"`      | Zve32f      | 6.11 [^dep]         |
| `"zve32x"`      | Zve32x      | 6.11 [^dep]         |
| `"zve64d"`      | Zve64d      | 6.11 [^dep]         |
| `"zve64f"`      | Zve64f      | 6.11 [^dep]         |
| `"zve64x"`      | Zve64x      | 6.11 [^dep]         |
| `"zvfbfmin"`    | Zvfbfmin    | 6.15                |
| `"zvfbfwma"`    | Zvfbfwma    | 6.15                |
| `"zvfh"`        | Zvfh        | 6.8                 |
| `"zvfhmin"`     | Zvfhmin     | 6.8                 |
| `"zvkb"`        | Zvkb        | 6.8                 |
| `"zvkg"`        | Zvkg        | 6.8                 |
| `"zvkn"`        | Zvkn        | 6.8                 |
| `"zvknc"`       | Zvknc       | 6.8                 |
| `"zvkned"`      | Zvkned      | 6.8                 |
| `"zvkng"`       | Zvkng       | 6.8                 |
| `"zvknha"`      | Zvknha      | 6.8                 |
| `"zvknhb"`      | Zvknhb      | 6.8                 |
| `"zvks"`        | Zvks        | 6.8                 |
| `"zvksc"`       | Zvksc       | 6.8                 |
| `"zvksed"`      | Zvksed      | 6.8                 |
| `"zvksg"`       | Zvksg       | 6.8                 |
| `"zvksh"`       | Zvksh       | 6.8                 |
| `"zvkt"`        | Zvkt        | 6.8                 |

Source: [`riscv.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/riscv.rs#L3).
