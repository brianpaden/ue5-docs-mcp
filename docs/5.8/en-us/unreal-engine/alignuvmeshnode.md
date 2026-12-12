# AlignUVMeshNode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/AlignUVMeshNode

> Application Version: 5.8

### Description

AlignUVMeshNode (v1)
Experimental

Align UVMesh Node

Input(s) :
BaseUVChannelIndex - Base UV channel index in case it differs from the ResizingMesh UV channel index, or -1 to use the same channel.

### Information

|  |  |
| --- | --- |
| Module | [MeshResizingDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingDataflowNodes?application_version=5.8) |
| Category | MeshResizing |
| Tags | Align UV Mesh |
| Type | FAlignUVMeshNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bScale |  | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ResizingMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| BaseMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| UVChannelIndex |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| BaseUVChannelIndex | Base UV channel index in case it differs from the ResizingMesh UV channel index, or -1 to use the same channel. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | -1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ResizingMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
| UVChannelIndex |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
