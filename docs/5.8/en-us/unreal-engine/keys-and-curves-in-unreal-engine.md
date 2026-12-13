# Keys and Curves

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/keys-and-curves-in-unreal-engine

> Application Version: 5.8

This document contains an overview of how to work with keys and curves within the Timeline editor in Blueprints.

### Blueprint

A **Curve** defines a track of interpolated points to evaluate over a given range. Curves can be **vectors**, **floats**, and **colors**. Each track can have any number of **keys** that define a time and value. The data can be interpolated between these keys to calculate the value at any point during the Timeline.

#### Working with Keys and Curves

In this example, you will create a **Curve Float** that defines a curve of interpolated float points to evaluate over a given range.

1. For creation the new **Actor** Blueprint Class, navigate to the **Content Browser**, select **Add (+) > Blueprint Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b8a8455e-be25-45dd-800f-708816385d31)
2. Select **Actor** as a Parent Class and name created blueprint **ExampleTimelineComponent**. ![Image](https://dev.epicgames.com/community/api/documentation/image/57fa1fa9-3460-4c57-acd5-7236b6f2dc3c)
3. Double-click your timeline component to open the **Timeline Editor**.
4. Navigate to the **Event Graph** window, right click the **Graph** search for and select the **Add Timeline** node. Double-click created timeline node to open **Timeline Editor** window. ![Image](https://dev.epicgames.com/community/api/documentation/image/afae556f-0a87-4c01-be06-70d5b74231f7)
5. Click the **Track(+) > Add Float Track** to add a CurveFloat to your Timeline Component. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/b34f6f5c-348a-4d48-991e-0cb3402382b6)
6. **Timeline Editor** with created CurveFloat looks as following: ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/9ed95c9e-b803-418d-83e5-d24f7a27cbc9)

#### Adding Keys

Keys are added by holding the **Shift** key and clicking on the gray bar, or by right clicking on the gray bar and selecting the action **Add Key To CurveFloat** from the drop down menu.

![Image](https://dev.epicgames.com/community/api/documentation/image/bcc1b21f-ea0f-4fe3-b7e1-dee41a4fded9)

#### Editing Keys

The time and value of the key can be set by clicking the key and entering the values into the time and value fields near the top of the track.

![Image](https://dev.epicgames.com/community/api/documentation/image/7691b1e2-00f4-40b6-a585-c512324e8939)

#### Deleting Keys

Selected keys can be deleted by pressing the **Delete** key on the keyboard, or by right clicking on the key you want to delete and selecting the action **Delete** from the context menu.

#### Moving Keys

To move a key along the timeline, select the key, then drag it. Multiple keys can be selected using the **Ctrl** key. Dragging horizontally will update the **Time** value of the key, while dragging vertically will update the **Value**.

[Video: V_Dc3sdO](https://dev.epicgames.com/community/api/cms/videos/V_Dc3sdO/embed.html)

#### Key Interpolation

By right-clicking a key, a context menu menu appears to choose the interpolation type for selected key.

![Image](https://dev.epicgames.com/community/api/documentation/image/bdb28e40-da38-4b69-89df-9b96edc34298)

Key interpolation only affects the curve between the key you interpolate for and the next key after that. For example, with all other keys set to **Linear**, and the center key set to **Auto**, the track will look similar to the image below.

![Image](https://dev.epicgames.com/community/api/documentation/image/8c67a0ce-0696-4a70-8f5b-9a9738058794)

Available interpolation types are:

- **Auto** ![Image](https://dev.epicgames.com/community/api/documentation/image/8c424555-d5ef-47a8-9ef3-2b4c8d069b7f)
- **User** ![Image](https://dev.epicgames.com/community/api/documentation/image/abcb1ea1-ef44-4e83-941b-d2d29aef963b)
- **Break** ![Image](https://dev.epicgames.com/community/api/documentation/image/a1901223-2bde-486a-bddf-bdc8dc63568b)
- **Linear** ![Image](https://dev.epicgames.com/community/api/documentation/image/095d26e0-c188-4e20-a42a-1e3a510a0744)
- **Constant** ![Image](https://dev.epicgames.com/community/api/documentation/image/cde7aaaa-3cf5-4a63-bb8d-c06b9e501e44)

#### External Curves

To the left of the main key area is a field where you can add an external curve asset from the **Content Browser** to that track.

![Image](https://dev.epicgames.com/community/api/documentation/image/f1926ed3-e9dd-4885-9996-c30a535016ef)

| External Curve Icon | Description |
| --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/a315ab2d-77f8-4622-b4d7-17e10cc657e8) | Use the curve selected in the **Content Browser** for this track. |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/656a5898-decd-4d4e-b3a5-68a1f259b2c9) | Browse in the **Content Browser** to select a curve for this track. |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/b16cebdc-0058-4308-bdd3-bf9d40dae993) | Convert an imported external curve to an internal curve so that keys and curves can be edited. |

You can also right-click any curve (with at least one key selected) and choose **Create External Curve**.

![Image](https://dev.epicgames.com/community/api/documentation/image/c660bd4b-4b9d-4655-a307-9258e572a790)

This brings up a context window in which you can edit the path for where the curve asset will be saved. In doing this, you can then use this curve again on other timelines.

![Image](https://dev.epicgames.com/community/api/documentation/image/5916953c-ec57-494e-8866-ca62170a4b61)

### C++

A **Curve** (**[UCurveBase](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Curves/UCurveBase?application_version=5.5)**) defines a track of interpolated points to evaluate over a given range. Curves can be **vectors**, **floats**, and **colors**. Each track can have any number of **keys** that define a time and value. The data can be interpolated between these keys to calculate the value at any point during the Timeline.

#### Working with Keys and Curves

In this example, you will create a **[UCurveFloat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Curves/UCurveFloat?application_version=5.5)** that defines a curve of interpolated float points to evaluate over a given range.

To create and instantiate a `UCurveFloat` to a **Timeline Component**, follow the steps below:

1. Navigate to the **Content Browser**, click **C++ Classes** folder, then click **Add (+)** button and select **New C++ Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/44c98a2c-cb88-460a-86f6-10a2b8d6eae4)
2. Select **Actor** as a **Parent Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/4d2664ad-0824-44ef-a79d-14f01721a659)
3. Name created Actor as **ExampleTimelineComponent**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/20ebda25-dc05-4e2c-b394-e114ce9af0e7)
4. When new Actor is created, **Visual Studio** automatically opens `ExampleTimelineComponent.h` and `ExampleTimelineComponent.cpp` files. Navigate to the `ExampleTimelineComponent.h` file and add the following to the `#include` section: ExampleTimelineComponent.h ```cpp #include "Components/TimelineComponent.h" ```
5. Next, in the `ExampleTimelineComponent` class definition, add the following code: ExampleTimelineComponent.h ```cpp protected: UPROPERTY(EditAnywhere, BlueprintReadWrite) UTimelineComponent* ExampleTimelineComp; public: UPROPERTY(EditAnywhere) UCurveFloat* ExampleTimelineCurve; ```
6. Compile your code.
7. Navigate to the **Content Browser**, select **Add (+) > Miscellaneous > Curve**. ![Image](https://dev.epicgames.com/community/api/documentation/image/56ad9c6f-d047-431f-8ca8-b3d1ca5137cb)
8. Select **CurveFloat** and name it **ExampleFloatTrack**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7d793b11-63ac-4ab2-9b45-ad3551dd699d)
9. In **Content Browser** navigate to the folder with your **ExampleTimelineComponent** class, right click it and select **Create Blueprint Class based on ExampleTimelineComponent**. Name it **BP\_ExampleTimelineComponent**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5d7972b5-b8d3-45e4-8e57-f2047139acaf)
10. Open the **BP\_ExampleTimelineComponent** class defaults, navigate to the **Detail** panel and assign your **Example Timeline Curve** with your **ExampleFloatTrack**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9e4b8db9-3b09-420a-b80f-4a3ce433c60a)
11. Double-click your **Example Float Track** from the Content Browser to open the **Timeline Editor**.

#### Adding Keys

Keys are added by pressing the **Enter** key, or by right clicking on the gray bar and selecting the action **Add Key** from the context menu.

![Image](https://dev.epicgames.com/community/api/documentation/image/9970ea3a-9072-4893-a946-f294b6ce116f)

#### Editing Keys

The time and value of the key can be set by clicking the key and entering the values into the time and value fields near the top of the track.

![Image](https://dev.epicgames.com/community/api/documentation/image/6d4e5b9f-5fb3-4467-9874-2d3ab3ee0ad0)

#### Deleting Keys

Selected keys can be deleted by pressing the **Delete** key on the keyboard, or by right clicking on the key you want to delete and selecting the action **Delete** from the context menu.

#### Moving Keys

To move a key along the timeline, select the key, then drag it. Multiple keys can be selected using the **Ctrl** key. Dragging horizontally will update the **Time** value of the key, while dragging vertically will update the **Value**.

[Video: V_SlfX0K](https://dev.epicgames.com/community/api/cms/videos/V_SlfX0K/embed.html)

#### Key Interpolation

By right-clicking a key, a context menu menu appears to choose the interpolation type for selected key.

![Image](https://dev.epicgames.com/community/api/documentation/image/0e91265a-7f18-4eea-997a-5c5b36c0f2e7)

Key interpolation only affects the curve between the key you interpolate for and the next key after that. For example, with all other keys set to **Linear**, and the center key set to **Cubic-Auto**, the track will look similar to the image below.

![Image](https://dev.epicgames.com/community/api/documentation/image/01de5f84-dd04-4ef1-bf03-361ed7126715)

Available interpolation types are:

- **Auto** ![Image](https://dev.epicgames.com/community/api/documentation/image/d39c25e0-9184-42fb-bf7b-9bebf08bc3c9)
- **User** ![Image](https://dev.epicgames.com/community/api/documentation/image/501477e1-8e4b-4202-9cec-c1b01998b6d6)
- **Break** ![Image](https://dev.epicgames.com/community/api/documentation/image/7aaec65a-025c-439e-8e03-5b1ae1178980)
- **Linear** ![Image](https://dev.epicgames.com/community/api/documentation/image/d3da9870-209f-40ff-9c55-407bf44a4132)
- **Constant** ![Image](https://dev.epicgames.com/community/api/documentation/image/fb089950-8e79-4d69-aabf-f97033f47adf)
