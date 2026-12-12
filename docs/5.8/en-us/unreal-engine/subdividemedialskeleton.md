# SubdivideMedialSkeleton

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SubdivideMedialSkeleton

> Application Version: 5.8

### Description

SubdivideMedialSkeleton (v2)

Subdivide a medial skeleton by splitting edges that exceed a target length

Input(s) :
MedialSkeleton [Intrinsic] - Medial skeleton to subdivide
TargetMesh [Intrinsic] - Mesh the skeleton was sampled from, used to re-cluster vertices after subdivision
TargetEdgeLengthRadiusFraction - If positive, target edge length as a fraction of a medial sphere radius on the edge (see Radius Reference)
RadiusReference - Which sphere radius to reference when computing radius-based target edge lengths
MinTargetEdgeLength - If positive, minimum target edge length
MaxTargetEdgeLength - If positive, maximum target edge length. Also used as the target directly when Radius Fraction and Min are both 0
bSubdivideOnSurfaces - If true, also subdivide edges that have associated triangles (splitting those triangles)
ReassignClusterPosErrorWt - Position error weight for re-clustering vertices after edge splits
bProjectNewMedialSpheres - If true, project newly-added spheres to the medial axis. Otherwise, new spheres will linearly interpolate their source edge spheres.

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | MedialSkeletonSampling |
| Tags | Subdivide Refine Split |
| Type | [FSubdivideMedialSkeletonDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FSubdivideMedialSkeletonDataflow-_1?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MedialSkeleton | Medial skeleton to subdivide | [FDataflowMedialSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowMedialSkeleton/FDataflowMedialSkeleton?application_version=5.8) | () |
| TargetMesh | Mesh the skeleton was sampled from, used to re-cluster vertices after subdivision | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| TargetEdgeLengthRadiusFraction | If positive, target edge length as a fraction of a medial sphere radius on the edge (see Radius Reference) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| RadiusReference | Which sphere radius to reference when computing radius-based target edge lengths | [ESubdivideEdgeRadiusReference](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/ESubdivideEdgeRadiusReference?application_version=5.8) | Average |
| MinTargetEdgeLength | If positive, minimum target edge length | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| MaxTargetEdgeLength | If positive, maximum target edge length. Also used as the target directly when Radius Fraction and Min are both 0 | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| bSubdivideOnSurfaces | If true, also subdivide edges that have associated triangles (splitting those triangles) | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| ReassignClusterPosErrorWt | Position error weight for re-clustering vertices after edge splits | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.200000 |
| bProjectNewMedialSpheres | If true, project newly-added spheres to the medial axis. Otherwise, new spheres will linearly interpolate their source edge spheres. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MedialSkeleton | Medial skeleton to subdivide | [FDataflowMedialSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowMedialSkeleton/FDataflowMedialSkeleton?application_version=5.8) |  |
| MedialSpheres |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FSphere](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
