# LASX loads, stores and constant vectors

- Open when a whole vector is read from memory at a constant or a register offset. [LASX load: `lasx_xvld` and `lasx_xvldx`](xvld-and-xvldx.md).
- Open when a whole vector is written to memory at a constant or a register offset. [LASX store: `lasx_xvst` and `lasx_xvstx`](xvst-and-xvstx.md).
- Open when one integer in memory must be copied into every lane. [LASX load and broadcast: `lasx_xvldrepl`](xvldrepl-load-and-broadcast.md).
- Open when a single element, picked by an immediate, must be written to memory. [LASX store of one lane: `lasx_xvstelm`](xvstelm-store-one-lane.md).
- Open when every lane gets a value known at compile time, without memory or a general register. [LASX constant vectors: `lasx_xvldi` and `lasx_xvrepli`](xvldi-and-xvrepli.md).
- Open when a scalar integer variable must fill every lane. [LASX broadcast from a general register: `lasx_xvreplgr2vr`](xvreplgr2vr-broadcast-scalar.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
