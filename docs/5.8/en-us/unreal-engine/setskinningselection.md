# SetSkinningSelection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetSkinningSelection

> Application Version: 5.8

### Description

SetSkinningSelection (v1)
Experimental

Set skin weights selection attributes.

Input(s) :
SelectionMapKey - Selection map key to be used in other nodes if necessary

### Information

|  |  |
| --- | --- |
| Module | [DataflowEditor](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEditor?application_version=5.8) |
| Category | Collection |
| Tags | Set the skin weights selection for a future correction |
| Type | FDataflowSetSkinningSelectionNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SelectionMapName | Map name to be used to select vertices to correct | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| VertexGroup | Target group in which the attributes are stored | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |
| CorrectionType | Selection map key to be used in other nodes if necessary | ESkinWeightsCorrectionType | Relax |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| SelectionMapKey | Selection map key to be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) | (Attribute="",Group="") |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
