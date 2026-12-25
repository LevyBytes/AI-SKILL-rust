# LSX loads, stores and constant vectors

- Open when a whole vector is read from memory at a constant or a register offset. [LSX load: `lsx_vld` and `lsx_vldx`](vld-and-vldx.md).
- Open when a whole vector is written to memory at a constant or a register offset. [LSX store: `lsx_vst` and `lsx_vstx`](vst-and-vstx.md).
- Open when one integer in memory must be copied into every lane. [LSX load and broadcast: `lsx_vldrepl`](vldrepl-load-and-broadcast.md).
- Open when a single element, picked by an immediate, must be written to memory. [LSX store of one lane: `lsx_vstelm`](vstelm-store-one-lane.md).
- Open when every lane gets a value known at compile time, without memory or a general register. [LSX constant vectors: `lsx_vldi` and `lsx_vrepli`](vldi-and-vrepli.md).
- Open when a scalar integer variable must fill every lane. [LSX broadcast from a general register: `lsx_vreplgr2vr`](vreplgr2vr-broadcast-scalar.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
