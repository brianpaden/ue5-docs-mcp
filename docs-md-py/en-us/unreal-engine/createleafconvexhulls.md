# CreateLeafConvexHulls

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CreateLeafConvexHulls

> Application Version: 5.8

### Description

CreateLeafConvexHulls (v1)

Create Leaf Convex Hulls Dataflow Node

Input(s) :
OptionalSelectionFilter - Optional transform selection to compute leaf hulls on -- if not provided, all leaf hulls will be computed.
SimplificationDistanceThreshold - Computed convex hulls are simplified to keep points spaced at least this far apart (except where needed to keep the hull from collapsing to zero volume).
RequireNegativeSpaceCovering - Negative space that must be used. Applies in addition to any automatically-detected covering added via ConvexDecompositionSettings.

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Utilities |
| Type | [FCreateLeafConvexHullsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCreateLeafConvexHullsDataflowNo-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| GenerateMethod | How convex hulls are generated -- computed from geometry, imported from external collision shapes, or an intersection of both options. | [EGenerateConvexMethod](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/EGenerateConvexMethod?application_version=5.8) | ComputedFromGeometry |
| IntersectIfComputedIsSmallerByFactor | If GenerateMethod is Intersect, only actually intersect when the volume of the Computed Hull is less than this fraction of the volume of the External Hull(s). | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| MinExternalVolumeToIntersect | If GenerateMethod is Intersect, only actually intersect if the volume of the External Hull(s) exceed this threshold. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| bComputeIntersectionsBeforeHull | Whether to compute the intersection before computing convex hulls. Typically should be enabled. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| DebugDrawRenderSettings |  | [FDataflowNodeDebugDrawSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowNodeDebugDrawSettings?application_version=5.8) | (RenderType=Wireframe,bTranslucent=True,Color=(R=0.000000,G=1.000000,B=0.000000,A=1.000000),LineWidthMultiplier=2.000000) |
| bRandomizeColor | Randomize color per convex hull | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| ColorRandomSeed | Random seed | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| SphereCoveringDebugDrawRenderSettings |  | [FDataflowNodeSphereCoveringDebugDrawSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowNodeSphereCoveringDebug-?application_version=5.8) | (bDisplaySphereCovering=False,RenderType=Wireframe,bTranslucent=True,LineWidthMultiplier=0.250000,ColorMethod=Single,Color=(R=1.000000,G=0.000000,B=0.000000,A=1.000000),ColorRandomSeed=0,ColorA=(R=1.000000,G=0.000000,B=0.000000,A=1.000000),ColorB=(R=0.000000,G=0.000000,B=1.000000,A=1.000000)) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| OptionalSelectionFilter | Optional transform selection to compute leaf hulls on -- if not provided, all leaf hulls will be computed. | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) | () |
| SimplificationDistanceThreshold | Computed convex hulls are simplified to keep points spaced at least this far apart (except where needed to keep the hull from collapsing to zero volume). | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10.000000 |
| ConvexDecompositionSettings |  | [FDataflowConvexDecompositionSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowConvexDecompositionSett-?application_version=5.8) | (MinSizeToDecompose=0.000000,MaxGeoToHullVolumeRatioToDecompose=1.000000,ErrorTolerance=0.000000,MaxHullsPerGeometry=-1,MinThicknessTolerance=0.000000,NumAdditionalSplits=4,bProtectNegativeSpace=False,bOnlyConnectedToHull=True,NegativeSpaceTolerance=2.000000,NegativeSpaceMinRadius=10.000000) |
| RequireNegativeSpaceCovering | Negative space that must be used. Applies in addition to any automatically-detected covering added via ConvexDecompositionSettings. | [FDataflowSphereCovering](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowSphereCovering?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| SphereCovering |  | [FDataflowSphereCovering](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowSphereCovering?application_version=5.8) |  |
