# BuildSplineSkinWeights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/BuildSplineSkinWeights

> Application Version: 5.8

### Description

BuildSplineSkinWeights (v1)
Experimental

Build spline skinning data from skeletal mesh

Input(s) :
Collection - Managed array collection to be used to store datas
VertexSelection - Vertex selection to focus the geometry transfer spatially
SkeletalMesh - SkeletalMesh used to compute spline skinning weights. Will be stored onto the groom asset
LODIndex - LOD used to build skinning weights
RootBones - Root bones to be used for spline skinning. Uses all bones if empty. Note that branches in the skeleton is currently not supported.
SamplesPerSegment - Number of spline samples per bone segment.

Output(s):
Collection [Passthrough] - Managed array collection to be used to store datas
SplineParamKey - Spline Skinning Parameter key
SplineBonesKey - Spline Bones key containing root and end spline bone. To be used in other nodes if necessary

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FBuildSplineSkinWeightsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FBuildSplineSkinWeightsDataflowN-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexSelection | Vertex selection to focus the geometry transfer spatially | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |
| SkeletalMesh | SkeletalMesh used to compute spline skinning weights. Will be stored onto the groom asset | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |
| LODIndex | LOD used to build skinning weights | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| RootBones | Root bones to be used for spline skinning. Uses all bones if empty. Note that branches in the skeleton is currently not supported. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8)> |  |
| SamplesPerSegment | Number of spline samples per bone segment. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 64 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| SplineParamKey | Spline Skinning Parameter key | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
| SplineBonesKey | Spline Bones key containing root and end spline bone. To be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
