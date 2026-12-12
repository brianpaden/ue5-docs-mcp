# Environment Light Mixer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/environment-light-mixer-in-unreal-engine

> Application Version: 5.8

The **Environment Light Mixer** is an editor window where you can create and edit a Level's environment lighting components for sky, clouds, atmosphere lights, sky lighting, and height fog. For designers and artists, it's a single window that enables you to edit these components quickly and choose the level of property detail you want access to.

![An overview of the Environment Light Mixer Window](https://dev.epicgames.com/community/api/documentation/image/13a9d86e-5a01-4b06-8c59-5c7ced2e8b53)

*Click image for full size.*

## Opening the Environment Light Mixer

Open the Environment Light Mixer from the **Main Menu** by selecting **Window > Env. Light Mixer**.

![From the Main Menu, select Window, then select Env. Light Mixer](https://dev.epicgames.com/community/api/documentation/image/2599d350-1019-4cc4-a96b-bb820075d4e3)

## Environment Light Mixer Interface

The Environment Light Mixer's interface is comprised of two primary elements:

![Environment Light Mixer Interface](https://dev.epicgames.com/community/api/documentation/image/299c89ce-a597-43ef-a51b-a6cae232ac98)

*Click image for full size.*

1. [Toolbar](https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.8#toolbar)
2. [Components Panels](https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.8)

### Toolbar

The **Toolbar** is where you'll add components and set the level of property detail that is visible in the Components Panels. Enable **Only show atmospheric lights** to list only a Directional Light that has **Atmosphere Sun Light** enabled.

![The Toolbar Element](https://dev.epicgames.com/community/api/documentation/image/e4091824-e9e8-4dbb-9b77-72a1d476ec18)

*Click image for full size.*

#### Adding Scene Components

When you open the Environment Light Mixer window, if you are starting from an empty Level, you will find the following components listed:

![Adding Scene Components from the Environment Light Mixer Window](https://dev.epicgames.com/community/api/documentation/image/88164764-6569-4cb3-86c2-50747fc7ebc0)

*Click image for full size.*

1. [Sky Light](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8)
2. [Atmosphere Light (a Directional Light with Atmosphere Sun Light enabled)](https://dev.epicgames.com/documentation/unreal-engine/directional-lights-in-unreal-engine?application_version=5.8)
3. [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8)
4. [Volumetric Cloud](https://dev.epicgames.com/documentation/unreal-engine/volumetric-cloud-component-in-unreal-engine?application_version=5.8)

If any of these components is added from the Place Actors panel or already exists in the scene, the list will automatically reflect what is not currently added. Likewise, when you remove a component from the scene, the create button becomes available again in the toolbar.

The toolbar also has a **Create Height Fog** button, which adds an Exponential Height Fog and works the same way.

### Controlling the Amount of Properties Detail

When one of the available components is referenced in your Level – whether you added it through the Environment Light Mixer, or it already exists – the component's properties are added to the Components Panel where you can adjust and edit various properties for each of them.

For those that want maximum control over editing of their components, you can change the amount of properties shown using the **details** dropdown in the toolbar:

![Using the Property Details Dropdown](https://dev.epicgames.com/community/api/documentation/image/a547408a-0de2-4da5-9ac6-de5a3bcf646e)

1. **Minimal** provides the bare essentials for components.
2. **Normal** provides the common properties for components.
3. **Normal+Advanced** provides common and advanced properties for components.

Below are examples of the amount of properties shown for the Directional Light using each detail amount:

|   |   |   |
| --- | --- | --- |
| ![Minimal Amount of Properties Detail](https://dev.epicgames.com/community/api/documentation/image/4c70368c-dd2c-48fd-ab4e-cd87033bbefa) | ![Normal Amount of Properties Detail](https://dev.epicgames.com/community/api/documentation/image/9a7da547-b40f-4d0a-942f-db21742e3335) | ![Normal and Andanced Amount of Properties Detail](https://dev.epicgames.com/community/api/documentation/image/21401f89-7990-4575-9632-a4b389b0e79f) |
| Minimal | Normal | Normal+Advanced |

*Click images for full size*

### Components Panels

The **Components Panels** lists any of the components available in the Toolbar to add to your scene. It includes components for Sky Atmosphere, Volumetric Clouds, a Directional Light, a Sky Light, and Exponential Height Fog.

By default, the properties displayed for each component are limited to their **Minimal** set but can be extended to show more using the [details](https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.8) dropdown in the toolbar.

![The Components Panels](https://dev.epicgames.com/community/api/documentation/image/3acc79c6-8844-4fec-83e9-132439992fa4)
