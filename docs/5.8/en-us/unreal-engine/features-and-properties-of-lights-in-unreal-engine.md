# Direct Lighting

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/features-and-properties-of-lights-in-unreal-engine

> Application Version: 5.8

An overview of the various properties and features that lights support.

Lights in Unreal Engine contain a large set of properties to work with, which are partly dependent on the [Light's mobility and type](light-types-and-their-mobility-in-unreal-engine.md).

Light properties are found in the **Details** panel when a light is selected in the Level. The light's **Mobility** (**Static**, **Stationary**, or **Movable**) determines what features and properties of the light are supported for the selected light.

![directional light properties](https://dev.epicgames.com/community/api/documentation/image/f73945e9-81c3-41aa-a8ad-de77382981d5)

_Light properties of a Directional Light._

## Things to Consider for Lights and their Properties

Before diving into the specific features and properties of Lights, you'll want to consider the following:

- What types of lights does your scene require to light it?
- What Mobility should your lights have?
- Lights with different mobilities can be mixed and matched as needed to light a scene. However, considerations must be considered for what that means for the lighting, shadows, and assets it affects within the Level. Not all properties support every mobility or light type.
- [Shadowing](shadowing-in-unreal-engine.md) is a broad subject with lighting. Mobilities, type of light, or even enabled lighting features in the Project Settings can affect how lighting works within the project.
- Some types of lights complement other standalone features, such as one for [Environmental Lighting](lighting-the-environment-in-unreal-engine.md).

## Setting Properties for Lights

The properties and features of lights can be found in the **Details** panel when a light is selected in the Level.

Each light must have its **Mobility** set to **Static**, **Stationary**, or **Movable**.

![light mobility selection](https://dev.epicgames.com/community/api/documentation/image/e614e040-7dd9-43bb-9e0c-78cd7b960d6f)

All properties of lights are listed no matter what selection is made, but the mobility affects some properties that are supported. Properties that don't apply to the light's mobility are greyed out. For example, Lightmass settings only affect mobilities set to Static or Stationary, so they're greyed out on Movable lights.

Explore the topics below to learn about some of the features and properties you can use with the Lights in your scenes and projects.

### General Light Features and Properties Topics

A listing of general concepts and features related to all, or most, types of lights you can use. These can be individual features of lights you can use, or properties of lights that work with larger features, like Global Illumination.

- [MegaLights](megalights-in-unreal-engine.md) — A whole new direct lighting path to place many dynamic and shadowed area lights in a scene.

- [Physical Lighting Units](using-physical-lighting-units-in-unreal-engine.md) — An overview of using physically based lighting units with light sources.

- [Global Illumination](global-illumination-in-unreal-engine.md) — A collection of topics on the global illumination options available to choose from.

- [Shadowing](shadowing-in-unreal-engine.md) — An overview of available shadowing methods and the properties they support.

- [Reflections Environment](reflections-environment-in-unreal-engine.md) — Systems for how reflections are captured and displayed on reflective surfaces.

- [Light Types and Their Mobility](light-types-and-their-mobility-in-unreal-engine.md) — The available types of lights to choose from and how their mobility settings affect lighting in the scene.

- [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) — An overview of Mesh Distance Fields and its available features that you can use when developing your games.

- [Lighting Channels](using-lighting-channels-in-unreal-engine.md) — An overview of using channels of a light source to light specific surfaces.

- [IES Light Profiles](using-ies-light-profiles-in-unreal-engine.md) — An overview of setting up and using IES textures with lights.

- [Light Functions](using-light-functions-in-unreal-engine.md) — An overview of using materials to mask a light's projected area.

## Directional Light Features and Properties Topics

The following features work with [Directional Lights](directional-lights-in-unreal-engine.md).

- [Light Shafts](using-light-shafts-in-unreal-engine.md) — An overview of using Directional Light to simulate light scattering through the atmosphere.

- [Sky Atmosphere Component](sky-atmosphere-component-in-unreal-engine.md) — A physically-based sky and atmosphere rendering system with time-of-day features and ground-to-space view transitions featuring aerial perspective.

- [Volumetric Cloud Component](volumetric-cloud-component-in-unreal-engine.md) — Real-time cloud rendering using volumetric materials.

## Sky Light Features and Properties Topics

The following features work with a [Sky Light](sky-lights-in-unreal-engine.md).

- [Environmental Light with Fog, Clouds, Sky and Atmosphere](environmental-light-with-fog-clouds-sky-and-atmosphere-in-unreal-engine.md) — Components and tools that enable users to build immersive worlds with environment lighting from fog, clouds, sky and atmosphere.
