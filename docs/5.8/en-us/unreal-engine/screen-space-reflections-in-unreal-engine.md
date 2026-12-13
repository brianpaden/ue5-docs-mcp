# Screen Space Reflections

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/screen-space-reflections-in-unreal-engine

> Application Version: 5.8

Effect which alters the reflection that appears on the surface of materials within scene view.

**Screen Space Reflection** is a post process effect that alters the appearance of objects on the surface of **Materials**. There are only a handful of options that can be tweaked for this effect which are outlined below.

Screen Space Reflections are used when the project's **Reflection Method** is set to **Screen Space**, in the Project Settings under **Engine > Rendering > Reflections**. You can also override the method for an area with a Post Process Volume's **Reflections > Method** setting. When Lumen Reflections are enabled, they replace Screen Space Reflections. SSR is still used as a fallback when scalability turns Lumen Reflections off, as the Medium reflection quality level does.

You can find the following settings in a Post Process Volume under **Reflections > Screen Space Reflections**.

| Property | Description |
| --- | --- |
| **Intensity** | Enable/Fade/Disable the Screen Space Reflection feature by percentage (avoid numbers between 0 and 1 for consistency). Any value below 1 turns Screen Space Reflections off. |
| **Quality** | 0=Lowest Quality while 100=Maximum Quality (50 is the default to provide better performance). |
| **Max Roughness** | Used to determine what roughness we fade the Screen Space Reflections (0.8 works well, smaller can run faster). The default is 0.6. |
