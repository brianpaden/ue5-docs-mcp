# Start Profiling Timer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/StartProfilingTimer

> Application Version: 5.8

### Description

Starts a profiling timer for debugging, used in conjunction with End Profiling Timer

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Debug |
| Tags | Measure,BeginProfiling,Profile |
| Type | [FRigUnit\_StartProfilingTimer](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_StartProfilingTimer?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable nodes together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| DebugDrawSettings | The debug draw settings for this node | [Rig VMDebug Draw Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDebugDrawSettings?application_version=5.8) | (DepthPriority=SDPG\_Foreground,Lifetime=-1.000000) |
