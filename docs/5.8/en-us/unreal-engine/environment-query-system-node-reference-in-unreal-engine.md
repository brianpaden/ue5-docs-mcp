# Environment Query System Node Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/environment-query-system-node-reference-in-unreal-engine

> Application Version: 5.8

Environment Query System Node Reference page.

An **Environment Query** is made up of many different pieces. You must call an Environment Query from a [Behavior Tree](behavior-trees-in-unreal-engine.md), and then the actual Environment Query will use its **Generator**, reference its **Contexts**, and use its **Tests** to give the Behavior Tree the highest weighted result.

| Node Type | Description |
| --- | --- |
| **Generator** | Produces the locations or Actors, referred to as **Items**, that will be tested and weighted. |
| **Contexts** | Provides a frame of reference for the various Tests and Generators. |
| **Tests** | Establishes how the Environment Query decides which Item from the Generator is the best option. |

Please refer to the links below for additional information on each subject.

- [EQS Node Reference: Generators](eqs-node-reference-generators-in-unreal-engine.md) — Describes how Generators are used within the EQS system.
- [EQS Node Reference: Tests](eqs-node-reference-tests-in-unreal-engine.md) — Describes how to use Tests within EQS to generate the "best" option.
- [EQS Node Reference: Contexts](eqs-node-reference-contexts-in-unreal-engine.md) — Describes how Contexts are used within Tests and Generators in the EQS system.
