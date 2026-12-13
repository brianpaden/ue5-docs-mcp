# Material Expressions Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-material-expressions-reference

> Application Version: 5.8

Reference for all Material expressions available for use in the Material Editor.

This page is a reference index for all **Material expression** nodes available in the [Material Editor](unreal-engine-material-editor-user-guide.md). Material Expressions are the building blocks for creating fully functional Materials in Unreal Engine.

Each Material expression is a self-contained black box that either outputs a set of one or more specific values, or performs a single operation on one or more inputs and then outputs the results of that operation.

## Parameters

Certain Material expressions are parameters, meaning you can modify their values (dynamically during runtime in some cases) in a [Material Instance](instanced-materials-in-unreal-engine.md) of the base material containing the parameter.

You should assign all parameters a unique name using the **Parameter Name** details property. This name is used to identify each specific parameter when you edit an instance in the [Material Instance Editor](unreal-engine-material-instance-editor-ui.md).

If two parameters of the same type have the same name within a Material, they are treated as the same parameter. Changing the value of one parameter in the Material Instance would change the value of both parameter expressions in the Material. You can set a default value for your parameters in the Details Panel. This default value is used in the Material Instance unless it is overridden and modified there.

## Material Expression Properties

All Material Expression nodes contain the same properties that provide different kinds of information. Below, we use a Texture Sample node to highlight these
on properties.

![Material Expression breakdown](https://dev.epicgames.com/community/api/documentation/image/a966d475-7795-4821-b438-a3f555b832d6)

| Number | Property Name | Description |
| --- | --- | --- |
| 1 | Description | All materials expressions have a common **Desc** (Description) property, which is accessible from the Details Panel. Any text entered into this in this property displays in the Material Editor just above the expression in the workspace. It can be used for any purpose, but usually serves as a good way to leave short notes about the purpose or function of the expression. |
| 2 | Title bar | Displays the name and/or pertinent information about the the Material Expression. |
| 3 | Inputs | Links to any values used by the Material Expression. |
| 4 | Outputs | Links that output the results of the Material Expression operation. |
| 5 | Preview | Displays a preview of the values that are output by the Material Expression. This updates automatically when realtime update is enabled and can be manually updated using the Spacebar. |

### Material Expression Types

These reference pages are organized according to the categories in the Material Editor palette.

- [Atmosphere Material Expressions](atmosphere-material-expressions-in-unreal-engine.md) — Material Expressions that affect fog and other atmospheric level effects.
- [Color Material Expressions](color-material-expressions-in-unreal-engine.md) — Material expressions that perform actions on color inputs.
- [Constant Material Expressions](constant-material-expressions-in-unreal-engine.md) — Material Expressions whose outputs generally do not change once set in the Editor or when play begins.
- [Coordinates Material Expressions](coordinates-material-expressions-in-unreal-engine.md) — Expressions that perform actions on texture coordinates or output values that can be used as, or to modify, texture coordinates.
- [Custom Material Expressions](custom-material-expressions-in-unreal-engine.md) — Material expressions that allow the use of custom, plain shader code.
- [Depth Material Expressions](depth-material-expressions-in-unreal-engine.md) — Material expressions that deal with depth of the pixel being rendered.
- [Font Material Expressions](font-material-expressions-in-unreal-engine.md) — Material Expressions that sample and output font assets.
- [Material Function Expressions](material-function-expressions-in-unreal-engine.md) — Material expressions that are used to create or execute Materials Functions.
- [Landscape Material Expressions](landscape-material-expressions-in-unreal-engine.md) — Material expressions for creating Materials apply to Landscape terrains.
- [Material Attributes Expressions](material-attributes-expressions-in-unreal-engine.md) — These expression nodes serve as a way to separate or combine various Material attributes, which is particularly useful when creating Layered Materials.
- [Math Material Expressions](math-material-expressions-in-unreal-engine.md) — Expressions that perform mathematical operations on one or more inputs.
- [Material Parameter Expressions](material-parameter-expressions-in-unreal-engine.md) — Expressions that expose properties to Material Instances to be overridden in child instances or modified at runtime.
- [Particle Material Expressions](particle-material-expressions-in-unreal-engine.md) — Expressions used for creating Materials for emitters in Particle Systems.
- [Texture Material Expressions](texture-material-expressions-in-unreal-engine.md) — Expressions that sample and output textures.
- [Utility Material Expressions](utility-material-expressions-in-unreal-engine.md) — Material expressions that perform various utility operations on one or more inputs.
- [Vector Material Expressions](vector-material-expressions-in-unreal-engine.md) — Material expressions that output a vector value, such as a position or normal.
- [Vector Operation Material Expressions](vector-operation-material-expressions-in-unreal-engine.md) — Material Expressions that perform operations on vector input values.

## Expression Index

This is a reference list of many, but not all, Material Expressions. All links shown here can also be accessed through the Expression Types pages listed above.
Additionally, you can use **Ctrl+F** to find the expression node you need and follow the link to its description.

[Atmosphere](atmosphere-material-expressions-in-unreal-engine.md)

- [AtmosphericFogColor](atmosphere-material-expressions-in-unreal-engine.md)

[Color](color-material-expressions-in-unreal-engine.md)

- [Desaturation](color-material-expressions-in-unreal-engine.md#desaturation)

[Constants](constant-material-expressions-in-unreal-engine.md)

- [Constant](constant-material-expressions-in-unreal-engine.md)
- [Constant2Vector](constant-material-expressions-in-unreal-engine.md)
- [Constant3Vector](constant-material-expressions-in-unreal-engine.md)
- [Constant4Vector](constant-material-expressions-in-unreal-engine.md)
- [DistanceCullFade](constant-material-expressions-in-unreal-engine.md)
- [PerInstanceFadeAmount](constant-material-expressions-in-unreal-engine.md)
- [PerInstanceRandom](constant-material-expressions-in-unreal-engine.md)
- [Time](constant-material-expressions-in-unreal-engine.md)
- [TwoSidedSign](constant-material-expressions-in-unreal-engine.md)
- [VertexColor](constant-material-expressions-in-unreal-engine.md)

[Coordinates](coordinates-material-expressions-in-unreal-engine.md)

- [ActorPositionWS](coordinates-material-expressions-in-unreal-engine.md)
- [CameraPositionWS](coordinates-material-expressions-in-unreal-engine.md)
- [LightmapUVs](coordinates-material-expressions-in-unreal-engine.md)
- [ObjectOrientation](coordinates-material-expressions-in-unreal-engine.md)
- [ObjectPositionWS](coordinates-material-expressions-in-unreal-engine.md)
- [ObjectRadius](coordinates-material-expressions-in-unreal-engine.md)
- [Panner](coordinates-material-expressions-in-unreal-engine.md)
- [ParticlePositionWS](coordinates-material-expressions-in-unreal-engine.md)
- [PixelNormalWS](coordinates-material-expressions-in-unreal-engine.md)
- [Rotator](coordinates-material-expressions-in-unreal-engine.md)
- [SceneTexelSize](coordinates-material-expressions-in-unreal-engine.md)
- [ScreenPosition](coordinates-material-expressions-in-unreal-engine.md)
- [TextureCoordinate](coordinates-material-expressions-in-unreal-engine.md)
- [VertexNormalWS](coordinates-material-expressions-in-unreal-engine.md)
- [ViewSize](coordinates-material-expressions-in-unreal-engine.md)
- [WorldPosition](coordinates-material-expressions-in-unreal-engine.md)

[Custom](custom-material-expressions-in-unreal-engine.md)

- [Custom](custom-material-expressions-in-unreal-engine.md)

[Depth](depth-material-expressions-in-unreal-engine.md)

- [DepthFade](depth-material-expressions-in-unreal-engine.md)
- [PixelDepth](depth-material-expressions-in-unreal-engine.md)
- [SceneDepth](depth-material-expressions-in-unreal-engine.md)

[Font](font-material-expressions-in-unreal-engine.md)

- [FontSample](font-material-expressions-in-unreal-engine.md)
- [FontSampleParameter](font-material-expressions-in-unreal-engine.md)

[Functions](material-function-expressions-in-unreal-engine.md)

- [FunctionInput](material-function-expressions-in-unreal-engine.md)
- [FunctionOutput](material-function-expressions-in-unreal-engine.md)
- [MaterialFunctionCall](material-function-expressions-in-unreal-engine.md)
- [StaticBool](material-function-expressions-in-unreal-engine.md)
- [StaticSwitch](material-function-expressions-in-unreal-engine.md)
- [TextureObject](material-function-expressions-in-unreal-engine.md)

[MaterialAttributes](material-attributes-expressions-in-unreal-engine.md)

- [BreakMaterialAttributes](material-attributes-expressions-in-unreal-engine.md)
- [MakeMaterialAttributes](material-attributes-expressions-in-unreal-engine.md)

[Math](math-material-expressions-in-unreal-engine.md)

- [Abs](math-material-expressions-in-unreal-engine.md)
- [Add](math-material-expressions-in-unreal-engine.md)
- [AppendVector](math-material-expressions-in-unreal-engine.md)
- [Ceil](math-material-expressions-in-unreal-engine.md)
- [Clamp](math-material-expressions-in-unreal-engine.md)
- [ComponentMask](math-material-expressions-in-unreal-engine.md)
- [Cosine](math-material-expressions-in-unreal-engine.md)
- [CrossProduct](math-material-expressions-in-unreal-engine.md)
- [Divide](math-material-expressions-in-unreal-engine.md)
- [DotProduct](math-material-expressions-in-unreal-engine.md)
- [Floor](math-material-expressions-in-unreal-engine.md)
- [Fmod](math-material-expressions-in-unreal-engine.md)
- [Frac](math-material-expressions-in-unreal-engine.md)
- [If](math-material-expressions-in-unreal-engine.md)
- [LinearInterpolate](math-material-expressions-in-unreal-engine.md)
- [Multiply](math-material-expressions-in-unreal-engine.md)
- [Normalize](math-material-expressions-in-unreal-engine.md)
- [OneMinus](math-material-expressions-in-unreal-engine.md)
- [Power](math-material-expressions-in-unreal-engine.md)
- [Sine](math-material-expressions-in-unreal-engine.md)
- [SquareRoot](math-material-expressions-in-unreal-engine.md)
- [Subtract](math-material-expressions-in-unreal-engine.md)

[**[Parameters](material-parameter-expressions-in-unreal-engine.md)**](designing-visuals-rendering-and-graphics/materials/material-expressions/parameters)

- [CollectionParameters](material-parameter-expressions-in-unreal-engine.md#collection-parameters)
- [DynamicParameter](material-parameter-expressions-in-unreal-engine.md#dynamic-parameter)
- [FontSampleParameter](material-parameter-expressions-in-unreal-engine.md#font-sample-parameter)
- [ScalarParameter](material-parameter-expressions-in-unreal-engine.md#scalar-parameter)
- [StaticBoolParameter](material-parameter-expressions-in-unreal-engine.md#static-bool-parameter)
- [StaticSwitchParameter](material-parameter-expressions-in-unreal-engine.md#static-switch-parameter)
- [StaticComponentMaskParameter](material-parameter-expressions-in-unreal-engine.md#static-component-mask-parameter)
- [VectorParameter](material-parameter-expressions-in-unreal-engine.md#vector-parameter)
- [TextureObjectParameter](material-parameter-expressions-in-unreal-engine.md#texture-object-parameter)
- [TextureSampleParameter2D](material-parameter-expressions-in-unreal-engine.md#texture-sample-parameter2-d)
- [TextureSampleParameterSubUV](material-parameter-expressions-in-unreal-engine.md#texture-sample-parameter-sub-uv)
- [TextureSampleParameterCube](material-parameter-expressions-in-unreal-engine.md#texture-sample-parameter-cube)
- [TextureSampleParameterMovie](material-parameter-expressions-in-unreal-engine.md#texture-sample-parameter-movie)

[Particles](particle-material-expressions-in-unreal-engine.md)

- [DynamicParameter](particle-material-expressions-in-unreal-engine.md)
- [ParticleColor](particle-material-expressions-in-unreal-engine.md)
- [ParticleDirection](particle-material-expressions-in-unreal-engine.md)
- [ParticleMacroUV](particle-material-expressions-in-unreal-engine.md)
- [ParticleMotionBlurFade](particle-material-expressions-in-unreal-engine.md)
- [ParticlePositionWS](particle-material-expressions-in-unreal-engine.md)
- [ParticleRadius](particle-material-expressions-in-unreal-engine.md)
- [ParticleRelativeTime](particle-material-expressions-in-unreal-engine.md)
- [ParticleSize](particle-material-expressions-in-unreal-engine.md)
- [ParticleSpeed](particle-material-expressions-in-unreal-engine.md)
- [SphericalParticleOpacity](particle-material-expressions-in-unreal-engine.md)
- [ParticleSubUV](particle-material-expressions-in-unreal-engine.md)
- [TextureSampleParameterSubUV](particle-material-expressions-in-unreal-engine.md)

[**[Terrain](landscape-material-expressions-in-unreal-engine.md)**](designing-visuals-rendering-and-graphics/materials/material-expressions/landscape)

- [LandscapeLayerBlend](landscape-material-expressions-in-unreal-engine.md#landscape-layer-blend)
- [LandscapeLayerCoords](landscape-material-expressions-in-unreal-engine.md#landscape-layer-coords)
- [LandscapeLayerSwitch](landscape-material-expressions-in-unreal-engine.md#landscape-layer-switch)

[Texture](texture-material-expressions-in-unreal-engine.md)

- [FontSample](texture-material-expressions-in-unreal-engine.md)
- [FontSampleParameter](texture-material-expressions-in-unreal-engine.md)
- [SceneColor](texture-material-expressions-in-unreal-engine.md)
- [TextureObject](texture-material-expressions-in-unreal-engine.md)
- [TextureSample](texture-material-expressions-in-unreal-engine.md)

[**[Utility](utility-material-expressions-in-unreal-engine.md)**](designing-visuals-rendering-and-graphics/materials/material-expressions/utility)

- [AntialiasedTextureMask](utility-material-expressions-in-unreal-engine.md#antialiased-texture-mask)
- [BlackBody](utility-material-expressions-in-unreal-engine.md#black-body)
- [BumpOffset](utility-material-expressions-in-unreal-engine.md#bump-offset)
- [ConstantBiasScale](utility-material-expressions-in-unreal-engine.md#constant-bias-scale)
- [DDX](utility-material-expressions-in-unreal-engine.md#ddx)
- [DDY](utility-material-expressions-in-unreal-engine.md#ddy)
- [DepthFade](utility-material-expressions-in-unreal-engine.md#depth-fade)
- [DepthOfFieldFunction](utility-material-expressions-in-unreal-engine.md#depth-of-field-function)
- [Desaturation](utility-material-expressions-in-unreal-engine.md#desaturation)
- [Distance](utility-material-expressions-in-unreal-engine.md#distance)
- [DistanceFieldGradient](utility-material-expressions-in-unreal-engine.md#distance-field-gradient)
- [DistanceToNearestSurface](utility-material-expressions-in-unreal-engine.md#distance-to-nearest-surface)
- [FeatureLevelSwitch](utility-material-expressions-in-unreal-engine.md#feature-level-switch)
- [Fresnel](utility-material-expressions-in-unreal-engine.md#fresnel)
- [LightmassReplace](utility-material-expressions-in-unreal-engine.md#lightmass-replace)
- [LinearInterpolate](utility-material-expressions-in-unreal-engine.md#linear-interpolate)
- [Noise](utility-material-expressions-in-unreal-engine.md#noise)
- [Previous Frame Switch](utility-material-expressions-in-unreal-engine.md#previous-frame-switch)
- [QualitySwitch](utility-material-expressions-in-unreal-engine.md#quality-switch)
- [RotateAboutAxis](utility-material-expressions-in-unreal-engine.md#distance)
- [SphereMask](utility-material-expressions-in-unreal-engine.md#sphere-mask)
- Thin Translucent
- [Vector Noise](utility-material-expressions-in-unreal-engine.md#vector-noise)

[VectorOps](vector-operation-material-expressions-in-unreal-engine.md)

- [AppendVector](vector-operation-material-expressions-in-unreal-engine.md)
- [ComponentMask](vector-operation-material-expressions-in-unreal-engine.md)
- [CrossProduct](vector-operation-material-expressions-in-unreal-engine.md)
- [DeriveNormalZ](vector-operation-material-expressions-in-unreal-engine.md)
- [DotProduct](vector-operation-material-expressions-in-unreal-engine.md)
- [Normalize](vector-operation-material-expressions-in-unreal-engine.md)
- [Transform](vector-operation-material-expressions-in-unreal-engine.md)
- [TransformPosition](vector-operation-material-expressions-in-unreal-engine.md)

[Vectors](vector-material-expressions-in-unreal-engine.md)

- [ActorPositionWS](vector-material-expressions-in-unreal-engine.md)
- [CameraPositionWS](vector-material-expressions-in-unreal-engine.md)
- [CameraVectorWS](vector-material-expressions-in-unreal-engine.md)
- [Constant2Vector](vector-material-expressions-in-unreal-engine.md)
- [Constant3Vector](vector-material-expressions-in-unreal-engine.md)
- [Constant4Vector](vector-material-expressions-in-unreal-engine.md)
- [LightVector](vector-material-expressions-in-unreal-engine.md)
- [ObjectBounds](vector-material-expressions-in-unreal-engine.md)
- [ObjectOrientation](vector-material-expressions-in-unreal-engine.md)
- [ObjectPositionWS](vector-material-expressions-in-unreal-engine.md)
- [ParticlePositionWS](vector-material-expressions-in-unreal-engine.md)
- [PixelNormalWS](vector-material-expressions-in-unreal-engine.md)
- [ReflectionVectorWS](vector-material-expressions-in-unreal-engine.md)
- [VertexNormalWS](vector-material-expressions-in-unreal-engine.md)
