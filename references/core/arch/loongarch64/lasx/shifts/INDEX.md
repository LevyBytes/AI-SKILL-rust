# LASX shifts and rotates

- Open when integer lanes are scaled up by powers of two, with a count per lane or one constant. [LASX shift left: `lasx_xvsll` and `lasx_xvslli`](xvsll-and-xvslli.md).
- Open when unsigned lanes are divided by powers of two and zeros enter at the top, with a count per lane or one constant. [LASX logical shift right: `lasx_xvsrl` and `lasx_xvsrli`](xvsrl-and-xvsrli.md).
- Open when signed lanes are divided by powers of two and must keep their sign, with a count per lane or one constant. [LASX arithmetic shift right: `lasx_xvsra` and `lasx_xvsrai`](xvsra-and-xvsrai.md).
- Open when unsigned lanes are divided by powers of two and the result must be rounded, not truncated. [LASX rounding logical shift right: `lasx_xvsrlr` and `lasx_xvsrlri`](xvsrlr-and-xvsrlri.md).
- Open when signed lanes are divided by powers of two and the result must be rounded, not truncated. [LASX rounding arithmetic shift right: `lasx_xvsrar` and `lasx_xvsrari`](xvsrar-and-xvsrari.md).
- Open when bits that leave a lane at the bottom must return at the top. [LASX rotate right: `lasx_xvrotr` and `lasx_xvrotri`](xvrotr-and-xvrotri.md).
- Open when all bytes slide by a constant number of positions. [LASX shifts by whole bytes: `lasx_xvbsll_v` and `lasx_xvbsrl_v`](xvbsll-and-xvbsrl.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
