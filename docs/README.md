# Supplementary documents

| File | Contents |
|---|---|
| [`DSL2_dataset_generation_instructions_v2.md`](DSL2_dataset_generation_instructions_v2.md) | Original design specification for the NetDSL-L2 dataset generator: the L2 → L1 → L0 lowering rules, per-topology parameter randomisation, and the noise model. Written in Japanese. |

> This document specifies the **v2** generator (`src/dsl2_dataset_v2.py`). The paper uses **v3**
> (`src/dsl2_dataset_v3.py`), which keeps the same DSL and lowering chain but widens the parameter
> distributions and scales the corpus to 19,200 samples. Read it as the design rationale behind the
> generator, not as a specification of the released data — for that, see the dataset card at
> [`utsubo12/netdsl-l2-synthetic-sem`](https://huggingface.co/datasets/utsubo12/netdsl-l2-synthetic-sem).
