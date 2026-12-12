# AuthorSceneCollisionCandidates

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/AuthorSceneCollisionCandidates

> Application Version: 5.8

### Description

AuthorSceneCollisionCandidates (v1)

Marks mesh vertices as candidates for scene collision raycasts. Each vertex has an associated
bone index to use as the origin of the raycast. The runtime distance between the vertex and the
bone designates the range of the scene query depth.

Input(s) :
VertexIndices - ! Indices to use with environment collisions. If this input is not connected, then all
! indicies are used.
OriginBoneIndex - ! Bone index to use as the world raycast origin. -1 denotes the component transform.

### Information

|  |  |
| --- | --- |
| Module | [ChaosFleshNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes?application_version=5.8) |
| Category | Flesh |
| Type | [FAuthorSceneCollisionCandidates](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes/FAuthorSceneCollisionCandidates?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bSurfaceVerticesOnly | ! Restricts vertices to only ones on the surface. All vertices otherwise. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexIndices | ! Indices to use with environment collisions. If this input is not connected, then all ! indicies are used. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
| OriginBoneIndex | ! Bone index to use as the world raycast origin. -1 denotes the component transform. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
