# MeshBoolean

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshBoolean

> Application Version: 5.8

### Description

MeshBoolean (v1)

Compute a Mesh Boolean between Mesh1 and Mesh2

Supported Boolean Operations:
Union (Mesh1 + Mesh2)
Difference (Mesh1 - Mesh2; removing what's inside of Mesh2 from Mesh1)
Intersection (Mesh1 & Mesh2; removing what's outside of Mesh2 from Mesh1)

Input(s) :
Mesh1 [Intrinsic] - Mesh input
Mesh2 [Intrinsic] - Mesh input

Output(s):
Mesh - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [GeometryDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryDataflowNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | [FMeshBooleanDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryDataflowNodes/FMeshBooleanDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Operation | Boolean operation | [EMeshBooleanOperationEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryDataflowNodes/EMeshBooleanOperationEnum?application_version=5.8) | Dataflow\_MeshBoolean\_Intersect |
| bWeldSharedEdges | Whether to weld common edges at the joins of the mesh boolean | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bSimplifyAlongNewEdges | Whether to simplify the result along new edges | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| PreserveUVQualityForMesh |  | [EDataflowMeshBooleanInputMeshEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryDataflowNodes/EDataflowMeshBooleanInputMeshEnu-?application_version=5.8) | First |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh1 | Mesh input | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |
| Mesh2 | Mesh input | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> |  |
