# Fading Lights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/fading-lights-in-unreal-engine

> Application Version: 5.8

An example use of a timeline in which we set up a fading light that also changes color.

### Blueprint

This document describes how to set up a light Actor that changes color and slowly fades away on contact.

This will be done using a [Point Light Component](point-lights-in-unreal-engine.md) containing a Box Component to serve as an overlap trigger and a Timeline component to manipulate the Point Light Actor.

[Video: V_WDc7ON](https://dev.epicgames.com/community/api/cms/videos/V_WDc7ON/embed.html)

#### Creating the Fading Light Actor

1. Create the new **Blueprint** project based on **Blank** template, name it **FadingLights**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/81523b3f-407d-4fab-9c04-7ed07a76f73c)
2. Navigate to the **Content Browser**, click the **Add (+)** button to create a new Blueprint **Actor** class named **BP\_LightActor.** ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/d8d09f76-3984-488d-9c15-1b1e6f7090fc)
3. **Double-click** the **BP\_LightActor** from the **Content Browser** to open it in the **Blueprint Editor** and open the **Class Defaults**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/8a59370e-59b6-4c21-b28c-b68af9987bef)
4. Navigate to the **Component** tab and click **Add(+)** button, select **Box Collision** from the dropdown menu, and rename it to **OverlapCollision**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7968c228-8e8a-4857-95eb-d1f7e8ea300b)
5. Navigate to the **Components** tab, select and drag the **OverlapCollision** onto the **DefaultSceneRoot** to make **OverlapCollision** the new Root Component. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/a881a49b-c10e-4da3-9c43-2c593576c481)
6. Click **Add(+)** in the **Component** tab, search for and select **Point Light**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f97b29bf-0c3b-4e8d-928c-36e8fcef1fe1)
7. Open the **Event Graph**, right-click the Graph, search for and select **Add Timeline** from the **Blueprint Context Menu**. Name the Timeline **PointLightTimeline**. ![Image](https://dev.epicgames.com/community/api/documentation/image/006beb93-c751-4ddb-94ef-df582ce84214)
8. Navigate to the **My Blueprint** tab and from the **Variables** category click the **(+)** button for adding a new variable of type **float**. Name the variable **BrightnessMultiplier** and compile blueprint. Set its **Default Value** to **20.0** in the **Detail** panel. ![Image](https://dev.epicgames.com/community/api/documentation/image/8e7dd066-81f3-43a4-b822-9d3ccc294920)
9. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/d3f8edb3-a706-4109-beb0-c3837f2b8344)

#### Setting Up the Brightness Track

When the player overlaps with the light Actor's box component bounds, the Timeline component will require a float curve to manipulate the brightness value of the Point Light component.

The luminosity will have an initial value of **5000** and will decrease to **0** over the span of **5** seconds.

1. Double-click the **PointLightTimeline** node to open the **Timeline Editor**, click **Track > Add Float Track**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/a95f76e1-f041-4b4c-b7cc-d4597a1db0bc)
2. Name the float curve track **LightBrightnessFloatTrack**, press **Shift** and click on the Graph for adding two keys to the track. Click on the first key and set its time-value to **(0, 5000)**, click the second key and set its time-value to **(5, 0)**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/c24acd8e-44c2-41f7-936b-ae102ce1c315)
3. The completed LightBrightnessFloat track will appear as it does below. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/ed444551-aca7-4791-91cd-8b35e8b91c53)

#### Setting Up The Color Track

When the player overlaps with the light Actor's box component bounds, the PointLight Timeline will require a linear color curve track to manipulate the point light component's color property.

1. From the **Timeline Editor** add a color curve track. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/a2bd7cfe-f801-41cc-9ed7-aa82c173ac3b)
2. Name the new color track **LightLinearColorTrack**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/325c85e4-a9ec-49c0-a5f4-2ce501d8134b)
3. Double-click the first color key to modify it with a time of **0**, and **RGB** value of: (**R**:1,**G:**0.665,**B**:0.015). ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/89128ae5-06a0-479b-b4c2-67f99cfa9d33)
4. Double-click the second color key to modify it with a time of **5**, and **RGB** value of: (**R**: 0, **G**: 0, **B**: 0). ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/b6330f09-a177-4d97-9257-22c291c59881)
5. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/911810eb-7416-4bb8-8faa-ad2b91390269)
6. Your completed color track will appear as it does below. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/2eb4ba95-bea9-498a-ad97-ade1be041568)

#### Work-In-Progress Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/6f84919f-81cf-44ed-8559-364f59062e7a)

_Click image for full size._

#### Creating the Collision Overlap Event and Update Logic

The Box Component requires the ability to trigger the TimelineComponent when an Actor enters its collision bounds.

Additionally, the PointLightTimeline will require update logic in order to change its luminosity and color.

1. Navigate to the **Components** tab in the **Blueprint Editor** and select the **OverlapCollision** box component. From the **Details** panel, scroll down to the **Events** category and click the **+** icon next to the **On Component Begin Overlap** Event. ![Image](https://dev.epicgames.com/community/api/documentation/image/a7fae688-d8a9-4d3e-9054-4bf0dfa5e616)
2. Drag off the **On Component Begin Overlap (OverlapCollision)** node's **execution** pin and connect it to the **PointTimelineComponent** node's **Play** pin. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0" TimelineName="PointLightTimeline" TimelineGuid=9B6871DF41CC70785FBD70A935625EAC NodePosX=448 NodePosY=80 bCanRenameNode=True ErrorType=1 NodeGuid=CD70BA9E43E1F7EB1FF420816FF55084 CustomProperties Pin (PinId=E50CDF574B8B5BE1ECFB4AB4CE506DCD,PinName="Play",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_ComponentBoundEvent_0 3608BECC49E96377DB2960B5B1108C19,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=7B459F68414F7C0977CD2191A446853E,PinName="PlayFromStart",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 41 lines --> — see [source](fading-lights-in-unreal-engine.md)
3. From the **Components** tab, drag the **PointLight** component into the **Event Graph**. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_VariableGet Name="K2Node_VariableGet_0" VariableReference=(MemberName="PointLight",bSelfContext=True) NodePosX=848 NodePosY=144 NodeGuid=5EB41437410885083479FEB985CC498E CustomProperties Pin (PinId=BE0F44F644A651B59B7B768F23043181,PinName="PointLight",Direction="EGPD_Output",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.PointLightComponent"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_2 B0B1479D4AF0E3B08F76A09E55059CE2,K2Node_Knot_0 F1E8A86F4F35354E9427F38B9E297E03,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=EF8864E146E66B02527255B9E06B6025,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=BlueprintGeneratedClass'"/Game/Blueprints/BP_LightActor.BP_LightActor_C"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=True,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ```
4. Drag off the **PointLight**'s pin, search for and add **Set Intensity** node in the actions menu. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_2" FunctionReference=(MemberParent=Class'"/Script/Engine.LightComponent"',MemberName="SetIntensity") NodePosX=1040 NodePosY=64 NodeGuid=23E0F4404C18096DF62804AFAA7BC709 CustomProperties Pin (PinId=9C312EB049C5A1020D6797A147DEABB8,PinName="execute",PinToolTip="\nExec",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 B34A88804DC700EB96C1A08A8BC63B0E,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=87A5CA2F43E3E67419AFD1A8953F299B,PinName="then",PinToolTip="\nExec",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_3 744D0148419A07627F1A9F978A0C575D,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=B0B1479D4AF0E3B08F76A09E55059CE2,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nLight Component Object Reference",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.LightComponent"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_VariableGet_0 BE0F44F644A651B59B7B768F23043181,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=FDEA2486488BDE31C3E56B9DDFB9CD27,PinName="NewIntensity",PinToolTip="New Intensity\nFloat (single-precision)",PinType.PinCategory="real",PinType.PinSubCategory="float",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",LinkedTo=(K2Node_PromotableOperator_0 69A2EF8C4A59A02C101F58AD8511E67A,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ```
5. From the **PointLightTimeline** node, drag off the **Light Brightness Float Track** pin, search for and add **Multiply** node in the actions menu. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_PromotableOperator Name="K2Node_PromotableOperator_0" bIsPureFunc=True FunctionReference=(MemberParent=Class'"/Script/Engine.KismetMathLibrary"',MemberName="Multiply_DoubleDouble") NodePosX=864 NodePosY=192 NodeGuid=64A7E68440746F350AC19F86346C4452 CustomProperties Pin (PinId=82EF0A4B4E496697FA249BB6F7507FDF,PinName="A",PinToolTip="A\nFloat (double-precision)",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 5D3D277B4502D9621FEE289C0C2C69A1,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=75D0A21342595E689923BA87FB4EF370,PinName="B",PinToolTip="B\nFloat (double-precision)",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_VariableGet_1 485EF0D44BC98AA6894EF282D5F53F5F,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=69A2EF8C4A59A02C101F58AD8511E67A,PinName="ReturnValue",PinToolTip="Return Value\nFloat (double-precision)\n\nMultiplication (A * B)",Direction="EGPD_Output",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_2 FDEA2486488BDE31C3E56B9DDFB9CD27,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ```
6. From the **My Blueprint** tab drag the **BrightnessMultiplier** float variable into the **Event Graph**, select **Get Brightness Multiplier**, then connect it to the **Multiply** node. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_VariableGet Name="K2Node_VariableGet_1" VariableReference=(MemberName="BrightnessMultiplier",MemberGuid=FCCF7F5E4A6E4FD75FAA849998FE2E92,bSelfContext=True) NodePosX=864 NodePosY=288 NodeGuid=3B08B13441FCF1AEDC7E3CA58137A9D2 CustomProperties Pin (PinId=485EF0D44BC98AA6894EF282D5F53F5F,PinName="BrightnessMultiplier",Direction="EGPD_Output",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",LinkedTo=(K2Node_PromotableOperator_0 75D0A21342595E689923BA87FB4EF370,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=8978695144D2F58451CFF4858B5A8790,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=BlueprintGeneratedClass'"/Game/Blueprints/BP_LightActor.BP_LightActor_C"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=True,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ```
7. Connect the **Update** pin of the **PointLightTimeline** to the **Set Intensity** node, then connect the **Return Value** pin of the **Multiply** node to the **New Intensity** input pin of the **Set Intensity** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/fe2032eb-ac08-494f-999c-1de0da8ffcb5)
8. Drag off the **PointLight** node, search for and select **Set Light Color** from the actions menu. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_3" FunctionReference=(MemberParent=Class'"/Script/Engine.LightComponent"',MemberName="SetLightColor") NodePosX=1296 NodePosY=64 NodeGuid=43D9BD7C4283FC673F36A1930C3243C6 CustomProperties Pin (PinId=744D0148419A07627F1A9F978A0C575D,PinName="execute",PinToolTip="\nExec",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_2 87A5CA2F43E3E67419AFD1A8953F299B,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=D792D59441A56ECC8C3D4CB3900F9C66,PinName="then",PinToolTip="\nExec",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=FE00319941A34DE91479318F2093ECE0,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nLight Component Object Reference",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.LightComponent"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Knot_1 808A85F1410FB25AEFC0C8B494E8DA53,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=BD932EBD48DCC38B6CA11F9AED634AB2,PinName="NewLightColor",PinToolTip="New Light Color\nLinear Color Structure",PinType.PinCategory="struct",PinType.PinSubCategory="",PinType.PinSubCategoryObject=ScriptStruct'"/Script/CoreUObject.LinearColor"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Knot_3 912593C04753CE1C51DEF2B3D7CFA5AD,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=6602709A43E5CCC5AB675882406E458C,PinName="bSRGB",PinToolTip="SRGB\nBoolean",PinType.PinCategory="bool",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="true",AutogeneratedDefaultValue="true",PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 11 lines --> — see [source](fading-lights-in-unreal-engine.md)
9. Connect the **Light Linear Color Track** pin of the **PointLightTimeline** node to the **New Light Color** pin of the **Set Light Color** node. Then connect the **execution** pin from the **Set Intensity** node to the **Set Light Color** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/9801c2fd-7233-471b-bd6a-135453ed496a)
10. Click **Compile** and **Save** buttons.

![Image](https://dev.epicgames.com/community/api/documentation/image/fed8461c-d636-4d6b-9791-f99744a1dbe6)

#### Finished Blueprint

**context_graph**

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0"
TimelineName="PointLightTimeline"
TimelineGuid=9B6871DF41CC70785FBD70A935625EAC
NodePosX=448
NodePosY=80
bCanRenameNode=True
ErrorType=1
NodeGuid=CD70BA9E43E1F7EB1FF420816FF55084
CustomProperties Pin (PinId=E50CDF574B8B5BE1ECFB4AB4CE506DCD,PinName="Play",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_ComponentBoundEvent_0 3608BECC49E96377DB2960B5B1108C19,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
CustomProperties Pin (PinId=7B459F68414F7C0977CD2191A446853E,PinName="PlayFromStart",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
```

<!-- truncated: 10 of 116 lines --> — see [source](fading-lights-in-unreal-engine.md)

#### Level Setup

To best demonstrate the functionality of the code you have written, you will need to remove all Light Sources Actors from the Level.

1. In the **Content Browser** navigate to the **BP\_LightActor** Asset, select it and drag it into the **Level**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/4a45db11-9891-4d6f-9131-61d4b94c6f72)
2. Select the **BP\_LightActor** in the **World Outliner**, navigate to the **Details** panel and set the **Location** settings to **(0, 0, 300)** and the **Scale** settings to **(10, 10, 10)**. ![Image](https://dev.epicgames.com/community/api/documentation/image/dd1013e6-85a2-43c0-8f71-4099fa4d2ec3)
3. Delete the **DirectionalLight Actor** in the **World Outliner**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f3de7e71-da0b-4c87-b0ad-5bc6a87a23f7)
4. Level should look as following. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/6791eb26-1764-498a-bd1c-defa68031425)

#### End Result

Now that the Light Actor and Level have been set up, click **Play (PIE)** to automatically take possession of the spectator Pawn.

You can control the spectator Pawn and navigate into the Light Actor's box component bounds.

Once the Timeline Component's Play function has been triggered, the light's color and luminosity should begin to change over a 5-second timespan.

[Video: V_QiFZio](https://dev.epicgames.com/community/api/cms/videos/V_QiFZio/embed.html)

### C++

This document describes how to set up a light Actor that changes color and slowly fades away on contact.

This will be done using a [Point Light Component](point-lights-in-unreal-engine.md) containing a Box Component to serve as an overlap trigger and a Timeline component to manipulate the Point Light Actor.

[Video: V_Kl41aZ](https://dev.epicgames.com/community/api/cms/videos/V_Kl41aZ/embed.html)

#### Creating the Fading Light Actor

1. Create the new **C++** project based on **Blank** template, name it **FadingLights**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/eccb0c73-253b-49bb-8992-5a0f6680a749)
2. Navigate to the **Content Browser**, click **C++ Classes** folder, then click **Add (+)** button and select **New C++ Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/b972f34c-6497-4494-8ac2-e271ee0ec17b)
3. Select **Actor** as a **Parent Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/54633a02-de33-4b04-9370-36dabac38e10)
4. Name created Actor as **LightActor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/07ba1cb1-4263-4811-b3a4-78d31aec16f8)
5. When new Actor is created, **Visual Studio** automatically opens `LightActor.h` and `LightActor.cpp` files. Navigate to the `LightActor.h` file and declare the following: LightActor.h ```cpp #include "Components/TimelineComponent.h" ```
6. Next, in the `LightActor` class definition, add the following code: LightActor.h ```cpp public: UPROPERTY(EditAnywhere) UCurveFloat* PointLightFloatCurve; UPROPERTY(EditAnywhere) UCurveLinearColor* PointLightColorCurve; protected: ``` <!-- truncated: 9 of 37 lines --> — see [source](fading-lights-in-unreal-engine.md)
7. Navigate to `LightActor.cpp` and add the following class libraries. LightActor.cpp ```cpp #include "Components/BoxComponent.h" #include "Components/PointLightComponent.h" ```
8. In the constructor for `ALightActor::ALightActor` declare the following: LightActor.cpp ```cpp ALightActor::ALightActor() { // Set this actor to call Tick() every frame. You can turn this off to improve performance if you don't need it. PrimaryActorTick.bCanEverTick = true; //Create our Default Components PointLightComp = CreateDefaultSubobject<UPointLightComponent>(TEXT("PointLightComp")); LightTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("LightTimelineComp")); LightOverlapVolume = CreateDefaultSubobject<UBoxComponent>(TEXT("LightOverlapVolume")); ``` <!-- truncated: 9 of 17 lines --> — see [source](fading-lights-in-unreal-engine.md)
9. Next, implement the Point Light component's `UFunction` methods: LightActor.cpp ```cpp void ALightActor::UpdateLightBrightness(float BrightnessOutput) { PointLightComp->SetLightBrightness(BrightnessOutput * 20.0f); } void ALightActor::UpdateLightColor(FLinearColor ColorOutput) { PointLightComp->SetLightColor(ColorOutput); } ```
10. Then, in the `BeginPlay` method, add the following code: LightActor.cpp ```cpp void ALightActor::BeginPlay() { Super::BeginPlay(); //Binding our float and color track to their respective functions UpdateBrightnessTrack.BindDynamic(this, &ALightActor::UpdateLightBrightness); UpdateColorTrack.BindDynamic(this, &ALightActor::UpdateLightColor); //If we have a float curve, bind it's graph to our update function if (PointLightFloatCurve) ``` <!-- truncated: 10 of 20 lines --> — see [source](fading-lights-in-unreal-engine.md)
11. Compile your code.
12. From the **Content Browser**, navigate to the **C++ Classes folder**.
13. Right click the **LightActor**, select **Create Blueprint Class based on LightActor**, and name the Blueprint Actor **BP\_LightActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/913e8a6e-4b3e-4e32-aec3-2271dd21b7af)

The BP\_LightActor's Class Defaults will appear as they do below:

![Image](https://dev.epicgames.com/community/api/documentation/image/6c6b3acd-bc09-4a36-bfbf-6e0704bf7e40)

_Click image for full size._

#### Work-In-Progress Code

LightActor.h

```cpp
//Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "LightActor.generated.h"

	UCLASS()
	class FADINGLIGHTS_API ALightActor : public AActor
```

<!-- truncated: 10 of 63 lines --> — see [source](fading-lights-in-unreal-engine.md)

LightActor.cpp

```cpp
//Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#include "LightActor.h"
	#include "Components/BoxComponent.h"
	#include "Components/PointLightComponent.h"

	// Sets default values
	ALightActor::ALightActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
```

<!-- truncated: 10 of 63 lines --> — see [source](fading-lights-in-unreal-engine.md)

#### Creating and Binding the Collision Overlap Event

The Box Component requires the ability to trigger the **TimelineComponent** when an Actor enters its collision bounds.

1. Navigate to the class definition of the `LightActor.h` file and declare the following under `BrightnessMultiplier`: LightActor.h ```cpp protected: UFUNCTION() void OnOverlapBegin(class UPrimitiveComponent* OverlappedComp, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex, bool bFromSweep, const FHitResult& SweepResult); ```
2. Next, navigate to the `LightActor.cpp` file and implement the `OnOverlapBegin` function. LightActor.cpp ```cpp void ALightActor::OnOverlapBegin(class UPrimitiveComponent* OverlappedComp, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex, bool bFromSweep, const FHitResult& SweepResult) { LightTimelineComp->Play(); } ```
3. Bind the overlap function in the `BeginPlay` method: LightActor.cpp ```cpp //Binding our Box Component to our Light Actor's Overlap Function LightOverlapVolume->OnComponentBeginOverlap.AddDynamic(this, &ALightActor::OnOverlapBegin); ```
4. Compile your code.

#### Finished Code

LightActor.h

```cpp
//Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "LightActor.generated.h"

	UCLASS()
	class FADINGLIGHTS_API ALightActor : public AActor
```

<!-- truncated: 10 of 68 lines --> — see [source](fading-lights-in-unreal-engine.md)

LightActor.cpp

```cpp
//Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	// Fill out your copyright notice in the Description page of Project Settings.

	#include "LightActor.h"
	#include "Components/BoxComponent.h"
	#include "Components/PointLightComponent.h"

	// Sets default values
	ALightActor::ALightActor()
```

<!-- truncated: 10 of 70 lines --> — see [source](fading-lights-in-unreal-engine.md)

#### Setting Up the Brightness Track

When the player overlaps with the light Actor's box component bounds, the Timeline component will require a float curve to manipulate the Point Light component's brightness value.

The luminosity will have an initial value of **5000** and will decrease to **0** over the span of **5** seconds.

1. Navigate to the **Content Browser**, select **Add (+) > Miscellaneous > Curve**. ![Image](https://dev.epicgames.com/community/api/documentation/image/687c5b7f-1f03-4b8d-9af8-168fce9cf379)
2. Select **CurveFloat** and name the Asset **BrightnessCurveFloat**. ![Image](https://dev.epicgames.com/community/api/documentation/image/182995c7-4d6d-4de2-a172-a0cf6b6faa48)
3. Double-click the **BrightnessCurveFloat** to open the **Timeline Editor**.
4. Add two keys to the Float Curve, by right clicking on the **Graph**, then select **Add Key**. Adjust time-value of the first key to the **(0, 5000)**. Adjust time-value of the second key to the **(5, 0)**. Your **BrightnessCurveFloat** should look as following: ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/ffcf364f-6234-4b8e-9127-1a18a4e718d8)
5. Save the **BrightnessCurveFloat**, then navigate back to the **Content Browser** and double-click the **BP\_LightActor** to open its **Class Defaults**.
6. Navigate to the **Details** panel and select **Brightness Curve Float** from the **Point Light Float Curve** dropdown menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/bb3657e2-d830-4f2f-841b-aacf0ebcc0dd)
7. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/f92a17c8-6694-447d-9797-58d476e9914e)

#### Setting Up the Color Track

When the player overlaps with the light Actor's box component bounds, the PointLight Timeline will require a linear color curve track to manipulate the Point Light component's color property.

1. Navigate to the **Content Browser**, select **Add (+) > Miscellaneous > Curve**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5f3cfb32-a7cd-4435-b574-e77d8f5497b1)
2. Select **CurveLinearColor** and name the asset **LinearColorCurve**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f44ca31d-00cc-405e-afc6-6dbd9a514c6f)
3. Double-click the **LinearColorCurve** to open the **Timeline Editor**.
4. Double-click the first color key to modify it, set **RGB** value of: (**R**:1, **G:**0.665, **B**:0.015). ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/4e667786-6e4f-433f-8da7-78a0425ab15c)
5. Double-click the second color key to modify it, set **RGB** value of: (**R**:0, **G:**0, **B**:0). ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/f16a3fb6-b808-464b-b34d-90b06955343e)
6. Select second **Point** on the **Graph** by clicking on it and set the time to **5** seconds. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/74991829-98df-4a1b-b070-a104df241083)
7. Your **LinearColorCurve** should look as following: ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/e4ad3c11-1e41-40f9-8615-aeeb2e5f57a3)
8. Save the **LinearColorCurve**, then navigate back to the Content Browser and double-click the **BP\_LightActor** to open its class defaults.
9. Navigate to the **Details Panel** and select **Brightness Curve Float** from the **Point Light Float Curve** dropdown menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/5da4ab70-cee2-4934-9a0b-3ce217705013)
10. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/919826a2-0719-4b17-a180-370287615fcf)

#### Level Setup

To best demonstrate the functionality of the code you have written, you will need to remove all Light Sources Actors from the Level.

1. In the **Content Browser** navigate to the **BP\_LightActor** Asset, select it and drag it into the **Level**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/0ddf77e3-eb7b-4e4a-800e-c9f791fea353)
2. Select the **BP\_LightActor** in the **World Outliner**, navigate to the **Details** panel and set the **Location** settings to **(0, 0, 300)** and the **Scale** settings to **(10, 10, 10)**. ![Image](https://dev.epicgames.com/community/api/documentation/image/2029bc21-e6a2-457b-a006-e75e20a53343)
3. Delete the **DirectionalLight Actor** in the **World Outliner**. ![Image](https://dev.epicgames.com/community/api/documentation/image/71a4986e-bc4a-4c96-849d-40c47cad32a9)
4. The Level should look as the following. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/c2cb3c7a-c8ed-462a-807f-98bb3d78de16)

#### End Result

Now that the Light Actor and Level have been set up, click **Play (PIE)** to automatically take possession of the spectator Pawn.

You can control the spectator Pawn and navigate into the Light Actor's box component bounds.

Once the Timeline Component's Play function has been triggered, the light's color and luminosity should begin to change over a 5-second timespan.

[Video: V_sNH6u1](https://dev.epicgames.com/community/api/cms/videos/V_sNH6u1/embed.html)
