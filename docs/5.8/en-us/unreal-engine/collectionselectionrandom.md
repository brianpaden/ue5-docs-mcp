# CollectionSelectionRandom

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionSelectionRandom

> Application Version: 5.8

### Description

CollectionSelectionRandom (v1)

Selects randomly in the collection from the specified group

Input(s) :
Collection [Intrinsic] - GeometryCollection for the selection
RandomSeed - Seed for the random generation, only used if Deterministic is on
RandomThreshold - Get selected if RandomValue < RandomThreshold

Output(s):
Collection [Passthrough] - GeometryCollection for the selection
Selection - Output selection. To set the selection type rt mouse click on the Selection output

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection |
| Type | [FCollectionSelectionRandomDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionSelectionRandomDatafl-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bDeterministic | If true, it always generates the same result for the same RandomSeed | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| RandomSeed | Seed for the random generation, only used if Deterministic is on | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| RandomThreshold | Get selected if RandomValue < RandomThreshold | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.500000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Selection | Output selection. To set the selection type rt mouse click on the Selection output | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
