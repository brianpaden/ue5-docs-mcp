# CollectionTransformSelectionFromIndexArray

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionTransformSelectionFromIndexArray

> Application Version: 5.8

### Description

CollectionTransformSelectionFromIndexArray (v1)

Convert index array to a transform selection

Input(s) :
Collection [Intrinsic] - Collection to use for the selection. Note only valid bone indices for the collection will be included in the output selection.
BoneIndices - Array of bone indices to convert to a trannsform selection

Output(s):
Collection [Passthrough] - Collection to use for the selection. Note only valid bone indices for the collection will be included in the output selection.
TransformSelection - Array of the selected bone indices

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection|Array |
| Type | [FCollectionTransformSelectionFromIndexArrayDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionTrans-_11?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use for the selection. Note only valid bone indices for the collection will be included in the output selection. | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| BoneIndices | Array of bone indices to convert to a trannsform selection | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use for the selection. Note only valid bone indices for the collection will be included in the output selection. | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| TransformSelection | Array of the selected bone indices | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) |  |
