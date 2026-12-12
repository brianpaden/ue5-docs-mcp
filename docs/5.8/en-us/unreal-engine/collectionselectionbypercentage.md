# CollectionSelectionByPercentage

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionSelectionByPercentage

> Application Version: 5.8

### Description

CollectionSelectionByPercentage (v1)

Selects specified percentage of elements in the collection from the specified group

Input(s) :
Selection [Intrinsic] - Selection to selectt from by percentage
Percentage - Percentage to keep from the elements
RandomSeed - Seed for the random generation, only used if Deterministic is on

Output(s):
Selection [Passthrough] - Selection to selectt from by percentage

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection |
| Type | [FCollectionSelectionByPercentageDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionSelectionByPercentage-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bDeterministic | If true, it always generates the same result for the same RandomSeed | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Selection | Selection to selectt from by percentage | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) | (Value=()) |
| Percentage | Percentage to keep from the elements | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 100 |
| RandomSeed | Seed for the random generation, only used if Deterministic is on | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Selection | Selection to selectt from by percentage | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
