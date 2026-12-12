# SkeletalMeshToMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SkeletalMeshToMesh

> Application Version: 5.8

### Description

SkeletalMeshToMesh (v2)
Experimental

Converts a SkeletalMesh into a DataflowMesh with Imported Vertex information

Input(s) :
SkeletalMesh - SkeletalMesh to convert

Output(s):
Mesh - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [MeshResizingDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingDataflowNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | FSkeletalMeshToMeshDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| LODLevel | Specifies the LOD level to use | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| bRecordImportedVertices | Generate from the SkeletalMeshLODModel (vertex order will match SKM vertex order). Record ImportedVertices (if available) as NonManifold mapping data. This requires Editor-Only data. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bUseMeshDescription | Generate from mesh description (vertex order will match mesh description / ImportedVertices). Requires Editor-Only data. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMesh | SkeletalMesh to convert | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
