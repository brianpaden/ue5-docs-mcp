# Uncluster

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/Uncluster

> Application Version: 5.8

### Description

Uncluster (v1)

Uncluster selected nodes

Input(s) :
Collection [Intrinsic] - Fractured GeometryCollection to uncluster
TransformSelection - Bone selection

Output(s):
Collection [Passthrough] - Fractured GeometryCollection to uncluster

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Cluster |
| Type | [FClusterUnclusterDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FClusterUnclusterDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Fractured GeometryCollection to uncluster | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| TransformSelection | Bone selection | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Fractured GeometryCollection to uncluster | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
