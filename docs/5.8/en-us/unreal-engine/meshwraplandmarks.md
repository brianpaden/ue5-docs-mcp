# MeshWrapLandmarks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshWrapLandmarks

> Application Version: 5.8

### Description

MeshWrapLandmarks (v1)
Experimental

Node for defining landmarks used by MeshWrapNode. The Mesh Wrap Landmark Selection Tool allows generating these landmarks via selection.

Input(s) :
Mesh - The mesh to define landmarks on.

Output(s):
Mesh [Passthrough] - The mesh to define landmarks on.
Landmarks - The defined landmarks (identifier, vertex pair). Can be hand-input/edited or generated using the Mesh Wrap Landmark Selection Tool

### Information

|  |  |
| --- | --- |
| Module | [MeshResizingDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingDataflowNodes?application_version=5.8) |
| Category | MeshResizing |
| Tags | Mesh Wrap Landmarks |
| Type | [FMeshWrapLandmarksNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingDataflowNodes/FMeshWrapLandmarksNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PointSize | Point size of displayed landmarks | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 5.000000 |
| bShowIndex | Display the landmark indices | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bShowIdentifier | Display the landmark identifier strings | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | The mesh to define landmarks on. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | The mesh to define landmarks on. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
| Landmarks | The defined landmarks (identifier, vertex pair). Can be hand-input/edited or generated using the Mesh Wrap Landmark Selection Tool | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMeshWrapLandmark](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingDataflowNodes/FMeshWrapLandmark?application_version=5.8)> |  |
