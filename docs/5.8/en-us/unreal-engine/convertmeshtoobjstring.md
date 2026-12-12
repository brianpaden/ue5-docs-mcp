# Convert Mesh to OBJ String

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ConvertMeshtoOBJString

> Application Version: 5.8

### Description

Convert Mesh to OBJ String (v1)

Convert a mesh to a string formatted as an OBJ file, which can be read by many external mesh viewers

Input(s) :
bInvertFaces - Whether to flip the orientation of the triangles in the OBJ output

Output(s):
StringOBJ - A string representing the input mesh in the OBJ file format

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Development |
| Type | [FMeshToOBJStringDebugDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMeshToOBJStringDebugDataflowNod-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |
| bInvertFaces | Whether to flip the orientation of the triangles in the OBJ output | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| StringOBJ | A string representing the input mesh in the OBJ file format | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
