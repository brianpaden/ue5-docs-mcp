# AddSolverDeformer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/AddSolverDeformer

> Application Version: 5.8

### Description

AddSolverDeformer (v1)

Add a graph deformer to the groom simulation

Input(s) :
PhysicsSolvers - Physics solvers to advance in time
SimulationTime - Delta time to use to advance the solver

Output(s):
PhysicsSolvers [Passthrough] - Physics solvers to advance in time

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsSolver](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsSolver?application_version=5.8) |
| Category | Physics|Solver |
| Tags | DataflowSimulationTag |
| Type | [FAddSolverDeformerDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsSolver/FAddSolverDeformerDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MeshDeformer | Graph deformer solver the component is using. Declared as base UMeshDeformer to be compatible with the MeshDeformer property type customization (which asserts the picker's AllowedClass is assignable to the property class). Cast to UOptimusDeformer at use sites. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMeshDeformer](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMeshDeformer?application_version=5.8)> | None |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SimulationTime | Delta time to use to advance the solver | [FDataflowSimulationTime](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowSimulation/FDataflowSimulationTime?application_version=5.8) | () |
| PhysicsSolvers | Physics solvers to advance in time | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FDataflowSimulationProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowSimulation/FDataflowSimulationProperty?application_version=5.8)> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolvers | Physics solvers to advance in time | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FDataflowSimulationProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowSimulation/FDataflowSimulationProperty?application_version=5.8)> |  |
