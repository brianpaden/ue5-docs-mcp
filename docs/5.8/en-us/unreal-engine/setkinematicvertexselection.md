# SetKinematicVertexSelection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetKinematicVertexSelection

> Application Version: 5.8

### Description

SetKinematicVertexSelection (v1)

Set VertexSelection to be kinematic. Note that kinematic particles need skin weights.

Input(s) :
VertexSelection - Vertex Selection set to be kinematic

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection |
| Tags | Set Vertex Collection to be kinematic |
| Type | [FGeometryCollectionSetKinematicVertexSelectionNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FGeometryCollect-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| KinematicValue |  | [ESetKinematicVertexSelectionKinematicValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/ESetKinematicVertexSelectionKine-?application_version=5.8) | SetKinematic |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexSelection | Vertex Selection set to be kinematic | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
