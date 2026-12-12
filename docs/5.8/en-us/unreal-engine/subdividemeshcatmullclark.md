# SubdivideMeshCatmullClark

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SubdivideMeshCatmullClark

> Application Version: 5.8

### Description

SubdivideMeshCatmullClark (v1)

Apply Catmull-Clark subdivision to a DataflowMesh using its polygroups as the control cage.
The subdivision is editor-only; in non-editor builds the input mesh is passed through unchanged.

Input(s) :
Mesh [Intrinsic] - DataflowMesh input/output
Subdivisions - Number of subdivision levels to apply

Output(s):
Mesh [Passthrough] - DataflowMesh input/output

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Tags | Polygroup OpenSubdiv |
| Type | FSubdivideMeshCatmullClarkDataflowNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bDefaultLayer | If true, use the mesh's default polygroup layer. If false, uses the extended polygroup layer at ExtendedLayerIndex. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| ExtendedLayerIndex | Index of the extended polygroup layer to use when bDefaultLayer is false | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| AutogenPolygroups | Whether to auto-generate polygroups (by finding likely quads) when the configured polygroup layer is missing or not subdividable. | EDataflowSubdivideAutogenPolygroupsMode | IfMissing |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | DataflowMesh input/output | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| Subdivisions | Number of subdivision levels to apply | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | DataflowMesh input/output | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
