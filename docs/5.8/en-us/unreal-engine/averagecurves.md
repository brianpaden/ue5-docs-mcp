# AverageCurves

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/AverageCurves

> Application Version: 5.8

### Description

AverageCurves (v1)
Experimental

Take an collection curve selection and generate a single curve collection that is the average of the input curves

Input(s) :
Collection - Managed array collection source of the curves to be average from
CurveSelection - Curve selection to use
NumSamples - Number of samples to use for averaged result curve

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Tags | Curves Guide Groom |
| Type | FDataflowAverageCurves |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection source of the curves to be average from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| CurveSelection | Curve selection to use | [FDataflowCurveSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowCurveSelection?application_version=5.8) | () |
| NumSamples | Number of samples to use for averaged result curve | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 8 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection source of the curves to be average from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
