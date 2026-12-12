# DeleteVertexTrianglePositionTargetBinding

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/DeleteVertexTrianglePositionTargetBinding

> Application Version: 5.8

### Description

DeleteVertexTrianglePositionTargetBinding (v1)

Delete vertex-triangle weak constraints (zero rest length springs) between VertexSelection1 and VertexSelection2.

Input(s) :
VertexSelection1 [Intrinsic] - This node deletes springs between VertexSelection1 and VertexSelection2.
VertexSelection2 [Intrinsic] - This node deletes springs between VertexSelection1 and VertexSelection2.

### Information

|  |  |
| --- | --- |
| Module | [ChaosFleshNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes?application_version=5.8) |
| Category | Flesh |
| Type | [FDeleteVertexTrianglePositionTargetBindingDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes/FDeleteVertexTri-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexSelection1 | This node deletes springs between VertexSelection1 and VertexSelection2. | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |
| VertexSelection2 | This node deletes springs between VertexSelection1 and VertexSelection2. | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
