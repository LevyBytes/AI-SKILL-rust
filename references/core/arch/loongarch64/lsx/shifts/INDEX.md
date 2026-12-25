# LSX shifts and rotates

- Open when integer lanes are scaled up by powers of two, with a count per lane or one constant. [LSX shift left: `lsx_vsll` and `lsx_vslli`](vsll-and-vslli.md).
- Open when unsigned lanes are divided by powers of two and zeros enter at the top, with a count per lane or one constant. [LSX logical shift right: `lsx_vsrl` and `lsx_vsrli`](vsrl-and-vsrli.md).
- Open when signed lanes are divided by powers of two and must keep their sign, with a count per lane or one constant. [LSX arithmetic shift right: `lsx_vsra` and `lsx_vsrai`](vsra-and-vsrai.md).
- Open when unsigned lanes are divided by powers of two and the result must be rounded, not truncated. [LSX rounding logical shift right: `lsx_vsrlr` and `lsx_vsrlri`](vsrlr-and-vsrlri.md).
- Open when signed lanes are divided by powers of two and the result must be rounded, not truncated. [LSX rounding arithmetic shift right: `lsx_vsrar` and `lsx_vsrari`](vsrar-and-vsrari.md).
- Open when bits that leave a lane at the bottom must return at the top. [LSX rotate right: `lsx_vrotr` and `lsx_vrotri`](vrotr-and-vrotri.md).
- Open when all bytes slide by a constant number of positions. [LSX shifts by whole bytes: `lsx_vbsll_v` and `lsx_vbsrl_v`](vbsll-and-vbsrl.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
