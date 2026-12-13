# Opening Doors

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/opening-doors-in-unreal-engine

> Application Version: 5.8

An example use of a timeline in which we set up a classic proximity-based opening door using Blueprints and C++.

### Blueprint

This tutorial demonstrates the use of a **[Timeline](programming-and-scripting/blueprints-visual-scripting/UserGuide/Timelines)** Blueprint to set up a proximity-based opening door.

![Image](https://dev.epicgames.com/community/api/documentation/image/8af6ac4f-61dc-453b-856f-ad34222763c6)

#### Creating the Door Actor

1. Create the new **Blueprint** project based on **Blank** template with **Starter Content** enabled, name it **TimelineDoorActor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/769de71d-f8f8-43b3-83ad-7289a3441539)
2. Navigate to **Content Browser** and click the **Add (+)** button to create a new Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/268c78e1-81b4-496a-9c11-29485f1871fe)
3. Select **Actor** as a Parent Class and name created blueprint **BP\_DoorActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/e6e1d111-829f-4c56-96dc-1ef047d2fa0a)
4. Double-click the **BP\_DoorActor** from the **Content Browser** to open it in the **Blueprint Editor** and open the **Class Defaults**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/2b2effaf-2ef1-4331-bbb7-24bad0ab0b1e)
5. Next, from the **Components** tab click the **Add** button and select **Static Mesh** to add a new **Static Mesh Component**. ![Image](https://dev.epicgames.com/community/api/documentation/image/25819239-291f-4c56-abf5-1a353374ad02)
6. Right-click your created **StaticMesh** component and select **Rename** to rename it to **DoorFrame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/e861b6af-5023-4575-b794-d359133b752b)
7. Next, from the **Components** tab click the **Add** button and select **Static Mesh** to add a new **Static Mesh Component**. (Repeating step 3)
8. Right-click your created **StaticMesh** component and select **Rename** to rename it to **Door**. ![Image](https://dev.epicgames.com/community/api/documentation/image/75a757c7-09a6-4b32-b5e0-08588e1119cb)
9. From the **Components** tab click the **Add** button again, select **Box Collision** from the dropdown menu and rename it to **Box**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ddabefd8-a6dc-49b3-9cbb-d93fc82eff42)
10. Next, open the **Event Graph** in **Blueprint Editor**, **right-click** the **Graph**, search for and add **Add Timeline** from the action contex menu. Name your Timeline **DoorTimelineComponent**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b64e012c-4c37-4871-8539-7d906d22f999)

#### Setting Up the Door Static Mesh

Next, you will need to set up the attachment hierarchy of your Components tab.

You will also need to set up the Static Mesh assets that will visually represent your DoorFrame and Door Static Mesh components.

1. From the **BP\_DoorActor**'s Components tab, select the **DoorFrame** static mesh and drag it over the **DefaultSceneRoot** component to make it the new **root component**. ![Image](https://dev.epicgames.com/community/api/documentation/image/39edc62c-4445-4b46-ad9e-10a6e049d4d7)
2. Select the **DoorFrame** static mesh in the **Components** tab and from the **Details** panel change the **Static Mesh** to **SM\_DoorFrame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a75dd6fe-26ec-4cda-a01f-01efe491ce40)
3. From the **Components** tab select the **Door** component. ![Image](https://dev.epicgames.com/community/api/documentation/image/fa4d449b-ce30-4dc5-8c0e-bd394b3e67a2)
4. Navigate to the **Details** panel and change the **Static Mesh** to **SM\_Door**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7fd0f006-27bc-4b82-a82b-e0db194fef90)
5. Navigate to the **Transform** category and change the **Y Location** value to **45.0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/87f7abfd-8947-4fa8-b141-6c1f8f4a0b46)
6. Click **Save** and **Compile** to save these changes to the **Bp\_DoorActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b7125c7c-2506-4122-b1b7-946b6b3f7802)

#### Creating a Timeline Float Track

The Timeline Component requires a [Timeline Curve](keys-and-curves-in-unreal-engine.md) to describe its movement animation. Each curve can contain multiple keys that define a time and value. Curves interpolate these keys to calculate the value at any point during the Timeline.

1. Double-click the **DoorTimelineComponent** in the **Event Graph** to open the **Timeline Editor**, then click **Track > Add Float Track** to add a new curve to the track. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/d56d0067-1f18-44b7-9d06-9b5c498781c1)
2. Name the curve **DoorRotationZ**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/bb3e3a39-efb0-42f5-9bae-2883397eee48)
3. Right-click to add two keys to your float curve track. One with the value **(0, 0)** and another with the value **(5, 90)**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/2b901492-7ef4-4e8b-8577-999cd2fb9951)
4. Press **Shift** and select both your keys, right-click, and from the **Key Interpolation** dropdown menu select **Auto** interpolation. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/8420f0f5-79fc-415d-8b5f-b72d127051c7)
5. After all adjustment, your float track should look as following. Save your float track. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/4f492aa1-999b-4dc7-9bfb-d73f3b383e39)

#### Update Event Track Logic

You will now need to create the update logic to rotate your Door static mesh.

1. Navigate to the **BP\_DoorActor's Components** tab, drag the **Door** static mesh into the **Event Graph**. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_VariableGet Name="K2Node_VariableGet_0" VariableReference=(MemberName="Door",bSelfContext=True) NodePosX=1408 NodePosY=480 NodeGuid=F639C745401E942C7FF257A62DE60E71 CustomProperties Pin (PinId=5946646742BACD33C24E8FA068BE0F82,PinName="Door",Direction="EGPD_Output",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.StaticMeshComponent"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_1 4B4057124CF1E3234E8B9284FBDE48F0,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=B11D2610425FB6A669A61B9EBCD7D00F,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=BlueprintGeneratedClass'"/Game/Blueprints/BP_DoorActor.BP_DoorActor_C"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=True,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ```
2. Drag off the **Door** pin, search for and add **SetRelativeRotation** node from the actions context menu. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_1" FunctionReference=(MemberParent=Class'"/Script/Engine.SceneComponent"',MemberName="K2_SetRelativeRotation") NodePosX=1616 NodePosY=400 AdvancedPinDisplay=Hidden NodeGuid=53A1DABD478618F4D9B683BB36694739 CustomProperties Pin (PinId=404456F84C7193707D9336B0E4A80336,PinName="execute",PinToolTip="\nExec",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 9BEFE34640037D3E43A02E9B826C77B4,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=DDA7E8E74F2D85FBC445F9A4EDCB987F,PinName="then",PinToolTip="\nExec",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=4B4057124CF1E3234E8B9284FBDE48F0,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nScene Component Object Reference",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.SceneComponent"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_VariableGet_0 5946646742BACD33C24E8FA068BE0F82,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=CD34574448671ACA3A4EF99548D731D6,PinName="NewRotation",PinToolTip="New Rotation\nRotator\n\nNew rotation of the component relative to its parent",PinType.PinCategory="struct",PinType.PinSubCategory="",PinType.PinSubCategoryObject=ScriptStruct'"/Script/CoreUObject.Rotator"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0, 0, 0",AutogeneratedDefaultValue="0, 0, 0",LinkedTo=(K2Node_CallFunction_2 853085C240613CE1093F039748599A8B,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 14 lines --> — see [source](opening-doors-in-unreal-engine.md)
3. Right-click the **Event Graph**, search for and add **Make Rotator** node from the actions context menu. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_2" bIsPureFunc=True FunctionReference=(MemberParent=Class'"/Script/Engine.KismetMathLibrary"',MemberName="MakeRotator") NodePosX=1360 NodePosY=544 NodeGuid=D96C6C9A4ED844DBFDED4C8FB2A22235 CustomProperties Pin (PinId=54E164B84AAD11DA6D2B388D156BE10C,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nKismet Math Library Object Reference",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.KismetMathLibrary"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultObject="/Script/Engine.Default__KismetMathLibrary",PersistentGuid=00000000000000000000000000000000,bHidden=True,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=F346FA36478B67530C91F59587619054,PinName="Roll",PinFriendlyName=NSLOCTEXT("", "080395114780BBB948664EA56BCEBCDE", "X (Roll)"),PinToolTip="X (Roll)\nFloat (single-precision)",PinType.PinCategory="real",PinType.PinSubCategory="float",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=C7C392CA42C8E8CF52EA9DA70BE4D534,PinName="Pitch",PinFriendlyName=NSLOCTEXT("", "9779984143DDC05072AF75B9BF44ABB8", "Y (Pitch)"),PinToolTip="Y (Pitch)\nFloat (single-precision)",PinType.PinCategory="real",PinType.PinSubCategory="float",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=3F087F3C4D1F92FD54DD79A0D85E70B2,PinName="Yaw",PinFriendlyName=NSLOCTEXT("", "9EE1C48F419DB03BEC25289BC79A55FD", "Z (Yaw)"),PinToolTip="Z (Yaw)\nFloat (single-precision)",PinType.PinCategory="real",PinType.PinSubCategory="float",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultValue="0.0",AutogeneratedDefaultValue="0.0",LinkedTo=(K2Node_Timeline_0 D5512EC94961955B4DC7A89BC95476B4,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 12 lines --> — see [source](opening-doors-in-unreal-engine.md)
4. Connect the **Door Rotation Z** float pin of the **DoorTimelineComponent** node to the **Z**(**Yaw**) pin of the **Make Rotator** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/892296bb-bd66-4648-8578-0cd44f55be91)
5. Connect the **Update** pin of the **DoorTimelineComponent** node to the input **exec** pin of the **SetRelativeRotation** node. Connect the **Return Value** pin of the **Make Rotator** node to the **New Rotation** pin of the **SetRelativeRotation** node. Your Blueprint Script should look as following: **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0" TimelineName="DoorTimelineComponent" TimelineGuid=CA17E1FC4C93F3D3F1C60FA461A6F628 NodePosX=1056 NodePosY=432 bCanRenameNode=True NodeGuid=DB233DE34010C514EF2BB8B7FF16E8C8 CustomProperties Pin (PinId=D3EAEE29454A22A3868A028A5147A171,PinName="Play",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_ComponentBoundEvent_0 0F42A90B4A0FC8F6538A7A888216EAF5,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=1228CB48474D97E3962E50AF8799E5B1,PinName="PlayFromStart",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=4ABD8970456B5A2178957D84C5101C7D,PinName="Stop",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 53 lines --> — see [source](opening-doors-in-unreal-engine.md)
6. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/efd7c466-9df6-490c-a830-cde00010bb0d)

#### Creating Binding Box Collision Overlap Events

The Box component requires the ability to react when an Actor enters or leaves its collision bounds.

1. Navigate to the **Components** tab of your **BP\_DoorActor** and select the **Box** component. ![Image](https://dev.epicgames.com/community/api/documentation/image/837764de-2429-43d0-8a75-8ce903c3c649)
2. From the **Details** panel, scroll down to the **Events** category and click the **+** icon next to the **On Component Begin Overlap** event. ![Image](https://dev.epicgames.com/community/api/documentation/image/39230b97-547e-4d6c-a034-464b0afdb72e)
3. Navigate to the **Components** tab of the **BP\_DoorActor** and select the **Box** component. ![Image](https://dev.epicgames.com/community/api/documentation/image/2165d5ff-e115-4745-8fba-e3fcf368d37d)
4. From the **Details** panel, scroll down to the **Events** category and click **+** icon next to the **On Component End Overlap** event. ![Image](https://dev.epicgames.com/community/api/documentation/image/529f2894-722f-4bb8-961a-a370f227600f)
5. Connect the **exec** pin of the **On Component Begin Overlap(Box)** node to the **Play** pin of the **DoorTimelineComponent** node. Connect the **exec** pin of the **On Component End Overlap(Box)** node to the **Reverse** pin of the **DoorTimelineComponent** node. Your Blueprint Script should look as following. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0" TimelineName="DoorTimelineComponent" TimelineGuid=CA17E1FC4C93F3D3F1C60FA461A6F628 NodePosX=1056 NodePosY=432 bCanRenameNode=True NodeGuid=DB233DE34010C514EF2BB8B7FF16E8C8 CustomProperties Pin (PinId=D3EAEE29454A22A3868A028A5147A171,PinName="Play",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_ComponentBoundEvent_0 0F42A90B4A0FC8F6538A7A888216EAF5,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=1228CB48474D97E3962E50AF8799E5B1,PinName="PlayFromStart",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=4ABD8970456B5A2178957D84C5101C7D,PinName="Stop",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 91 lines --> — see [source](opening-doors-in-unreal-engine.md)
6. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/922279f1-838d-484f-9826-aae3148479ec)

#### Placing Your Actor into the Level

1. Navigate to the **Content Browser**, select your **BP\_DoorActor** and drag it to the **Level**. Navigate to the **Detailed** panel, select the **Box** component and adjust **Location** and **Scale** settings under **Transform** section as shown below. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/362371cf-3889-4095-8c36-980b180515e1)
2. Click **Play (PIE)** button. ![Using the WASD keys, you can control your spectator Pawn. Upon navigating to the collision bounds of your DoorActor, you can observe the timeline play as the door opens. Upon exiting the bounds, you can observe it play in reverse.](https://dev.epicgames.com/community/api/documentation/image/af2c95a5-1766-4056-a909-909a52ac5cac)

#### Finished Blueprint

**BP\_DoorActor**

**context_graph**

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0"
TimelineName="DoorTimelineComponent"
TimelineGuid=CA17E1FC4C93F3D3F1C60FA461A6F628
NodePosX=1056
NodePosY=432
bCanRenameNode=True
NodeGuid=DB233DE34010C514EF2BB8B7FF16E8C8
CustomProperties Pin (PinId=D3EAEE29454A22A3868A028A5147A171,PinName="Play",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_ComponentBoundEvent_0 0F42A90B4A0FC8F6538A7A888216EAF5,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
CustomProperties Pin (PinId=1228CB48474D97E3962E50AF8799E5B1,PinName="PlayFromStart",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
CustomProperties Pin (PinId=4ABD8970456B5A2178957D84C5101C7D,PinName="Stop",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
```

<!-- truncated: 10 of 91 lines --> — see [source](opening-doors-in-unreal-engine.md)

### C++

An example C++ **[Timeline](programming-and-scripting/blueprints-visual-scripting/UserGuide/Timelines)** is used to set up a classic proximity-based opening door.

[Video: V_GzQF3o](https://dev.epicgames.com/community/api/cms/videos/V_GzQF3o/embed.html)

#### Creating the Door Actor

1. Create the new **C++** project based on **Blank** template with **Starter Content** enabled, name it **TimelineDoorActor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/16553dca-376a-4900-8d76-29f0a03467f3)
2. Navigate to the **Content Browser**, click **C++ Classes** folder, then click **Add (+)** button and select **New C++ Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/d7793964-1e11-4c85-a05b-8d8c67d79be7)
3. Select **Actor** as a **Parent Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/85a7bf5a-6284-4c13-8ae3-f3425b84c06c)
4. Name created Actor as **DoorActor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/5f5c800d-9571-4fe2-a9d4-7f7d41f6c007)
5. When new Actor is created, **Visual Studio** automatically opens `DoorActor.h` and `DoorActor.cpp` files. Navigate to the `DoorActor.h` file and declare the following: DoorActor.h ```cpp #include "Components/TimelineComponent.h" ```
6. Next, in the `DoorActor` class definition, add the following code: DoorActor.h ```cpp protected: //MeshComponents to represent Door assets UPROPERTY(VisibleAnywhere, BlueprintReadWrite) UStaticMeshComponent* DoorFrame; UPROPERTY(VisibleAnywhere, BlueprintReadWrite) UStaticMeshComponent* Door; //TimelineComponent to animate Door meshes UPROPERTY(VisibleAnywhere, BlueprintReadWrite) ``` <!-- truncated: 10 of 15 lines --> — see [source](opening-doors-in-unreal-engine.md)
7. Navigate to the `DoorActor.cpp`. You will need to include the following class library to utilize your Box Component. DoorActor.cpp ```cpp #include "Components/BoxComponent.h" ```
8. In the constructor of your `ADoorActor::ADoorActor` declare the following: DoorActor.cpp ```cpp // Sets default values ADoorActor::ADoorActor() { // Set this actor to call Tick() every frame. You can turn this off to improve performance if you don't need it. PrimaryActorTick.bCanEverTick = true; //Create our Default Components DoorFrame = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("DoorFrameMesh")); Door = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("DoorMesh")); DoorTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("DoorTimelineComp")); ``` <!-- truncated: 10 of 17 lines --> — see [source](opening-doors-in-unreal-engine.md) > [!NOTE] > *Note*: We keep the door's relative transform as an attachment rule, in order to manipulate it later with a custom method for our Door Actor. > For further documentation, see [FAttachmentTransformRules](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Engine/FAttachmentTransformRules?application_version=5.5).
9. Compile your code.

#### Setting Up the Door Static Mesh

You will need to set up the **Static Mesh** assets that will visually represent your DoorFrame and Door Static Mesh components.

1. From the **Content Browser**, navigate to your **C++ Classes folder**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ce5d2e5d-69fb-4a06-a534-e0ad67b04565)
2. Right click your **DoorActor** class, select **Create Blueprint Class based on DoorActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ebb5fc07-6cbb-4b32-82a6-885e692c638d)
3. Name your Blueprint Actor **Bp\_DoorActor** and place it in appropriate folder. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/7829189c-2502-479a-8d6e-0ce0a267d5c2)
4. From the **Components** tab, select the **DoorFrame** Static Mesh component. ![Image](https://dev.epicgames.com/community/api/documentation/image/9d690f91-0da4-44f3-98a8-ea53e647f363)
5. Navigate to the **Details panel** and change the **Static Mesh** to **SM\_DoorFrame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/989ed7ef-dff8-4022-bf8c-bce785bd835e)
6. Navigate to the **Components** tab, select the **DoorMesh** component. ![Image](https://dev.epicgames.com/community/api/documentation/image/dd2c6e48-f119-4d1b-b0a8-11fb92a91f78)
7. From the **Details** panel change the **Static Mesh** to **SM\_Door**. ![Image](https://dev.epicgames.com/community/api/documentation/image/c1cb7d28-9899-45fa-acce-030cc2ae6e38)
8. Then navigate to the **Transform** category and change the **Y Location** value to **45.0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ee0d35ee-d1b3-41d3-ba80-1fa0dbcae1e3)
9. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/572f6135-0bea-4899-82ee-f3b3e0c0b3ca)

#### Creating UCurveFloat and Timeline Event Tracks

The Timeline Component requires a [Timeline Curve](keys-and-curves-in-unreal-engine.md). Each curve can contain multiple keys that define a time and value.Curves interpolate these keys to calculate the value at any point during the Timeline.

For this example, we will be using a [UCurveFloat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Curves/UCurveFloat?application_version=5.5).

1. Navigate to the `ADoorActor` class definition in `DoorActor.h` and declare the following variables: DoorActor.h ```cpp public: // Variable to hold the Curve asset UPROPERTY(EditAnywhere) UCurveFloat* DoorTimelineFloatCurve; private: //Float Track Signature to handle our update track event FOnTimelineFloat UpdateFunctionFloat; //Function which updates our Door's relative location with the timeline graph ``` <!-- truncated: 10 of 12 lines --> — see [source](opening-doors-in-unreal-engine.md)
2. Navigate to `DoorActor.cpp` and implement the `UpdateTimelineComp` method: DoorActor.cpp ```cpp void ADoorActor::UpdateTimelineComp(float Output) { // Create and set our Door's new relative location based on the output from our Timeline Curve FRotator DoorNewRotation = FRotator(0.0f, Output, 0.f); Door->SetRelativeRotation(DoorNewRotation); } ```
3. Then, in the `BeginPlay` method, add the following code: DoorActor.cpp ```cpp //Binding our float track to our UpdateTimelineComp Function's output UpdateFunctionFloat.BindDynamic(this, &ADoorActor::UpdateTimelineComp); //If we have a float curve, bind it's graph to our update function if (DoorTimelineFloatCurve) { DoorTimelineComp->AddInterpFloat(DoorTimelineFloatCurve, UpdateFunctionFloat); } ```
4. Compile your code.

#### Work-In-Progress Code

DoorActor.h

```cpp
// Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.
	#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "DoorActor.generated.h"

	UCLASS()
	class TIMELINEDOORACTOR_API ADoorActor : public AActor
	{
```

<!-- truncated: 10 of 53 lines --> — see [source](opening-doors-in-unreal-engine.md)

DoorActor.cpp

```cpp
//Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#include "DoorActor.h"
	#include "Components/BoxComponent.h"

	// Sets default values
	ADoorActor::ADoorActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
```

<!-- truncated: 10 of 51 lines --> — see [source](opening-doors-in-unreal-engine.md)

#### Creating and Binding Collision Overlap Events

The Box Component requires the ability to react when an Actor enters or leaves its collision bounds.

1. Navigate to the class definition of your `DoorActor.h` file and declare the following: DoorActor.h ```cpp // Begin and End Overlap Events for our DoorProxVolume UFUNCTION() void OnOverlapBegin(class UPrimitiveComponent* OverlappedComp, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex, bool bFromSweep, const FHitResult& SweepResult); UFUNCTION() void OnOverlapEnd(class UPrimitiveComponent* OverlappedComp, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex); ```
2. Next, navigate to your `DoorActor.cpp` file to implement your `OnOverlapBegin` and `OnOverlapEnd` class methods: DoorActor.cpp ```cpp void ADoorActor::OnOverlapBegin(UPrimitiveComponent * OverlappedComp, AActor * OtherActor, UPrimitiveComponent * OtherComp, int32 OtherBodyIndex, bool bFromSweep, const FHitResult & SweepResult) { DoorTimelineComp->Play(); } void ADoorActor::OnOverlapEnd(UPrimitiveComponent * OverlappedComp, AActor * OtherActor, UPrimitiveComponent * OtherComp, int32 OtherBodyIndex) { DoorTimelineComp->Reverse(); } ```
3. Bind your overlap functions in the `BeginPlay` method, as following: DoorActor.cpp ```cpp void ADoorActor::BeginPlay() { Super::BeginPlay(); //Binding our float track to our UpdateTimelineComp Function's output UpdateFunctionFloat.BindDynamic(this, &ADoorActor::UpdateTimelineComp); //If we have a float curve, bind it's graph to our update function if (DoorTimelineFloatCurve) { ``` <!-- truncated: 10 of 17 lines --> — see [source](opening-doors-in-unreal-engine.md)
4. Compile your code.

#### Creating a Curve Asset in the Unreal Editor

You must create a **Curve Asset** in the **Unreal Editor** to assign it to your Timeline Actor Blueprint.

1. Navigate to the **Content Browser**, select **Add (+) > Miscellaneous > Curve**. ![Image](https://dev.epicgames.com/community/api/documentation/image/94f94f8c-14e7-4b9f-b71c-3e5d34712d2e)
2. Select **CurveFloat** and name the Asset **DoorCurveFloat**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b179ae03-d970-401c-b9c8-9d41b24c0957)
3. Double-click created **DoorCurveFloat** to open the **Timeline Editor**.
4. Add two keys to the Float Curve, by right clicking on the **Graph**, then select **Add Key**. Adjust time-value of the first key to the **(0, 0)**. Adjust time-value of the second key to the **(4, 90)**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/de5198c0-9ecb-4fed-8ffd-f4291a3c5d79) > [!NOTE] > For more information on editing **Timeline** curves, see [Keys and Curves](keys-and-curves-in-unreal-engine.md).
5. Press **Shift** and click to select both your keys, right click on the **Graph** and set them to **Auto** interpolation. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/11d8a328-9b33-43e5-bee1-01180bc2a0a2)
6. Your Curve now should look as following. Save your **DoorCuveFloat** and close **Timeline Editor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/efa3df1d-e9fa-42c7-beb7-2c76979fb28c)
7. Open your **Bp\_DoorActor** and select the **Bp\_DoorActor** from the **Components** tab. ![Image](https://dev.epicgames.com/community/api/documentation/image/2fa63d46-d20b-46c6-8fbe-fc3fc0d5e1cb)
8. Navigate to the **Details** panel and select **DoorCurveFloat** from the **Door Timeline Float Curve** dropdown menu of the **Door Action** section. ![Image](https://dev.epicgames.com/community/api/documentation/image/4d89235f-3ec6-458f-b7e5-54caa3d2d137)
9. Navigate to the **Content Browser** and place the **Bp\_DoorActor** into the **Level**.
10. Compile and Save, then press PIE. [Video: V_2PfTKI](https://dev.epicgames.com/community/api/cms/videos/V_2PfTKI/embed.html) *Using input with WASD, you can control your spectator Pawn. Upon navigating to the collision bounds of your DoorActor, you can observe the timeline play, and upon exiting the bounds, you can observe it play in reverse.*

#### Finished Code

DoorActor.h

```cpp
// Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "DoorActor.generated.h"

	UCLASS()
	class TIMELINEDOORACTOR_API ADoorActor : public AActor
```

<!-- truncated: 10 of 61 lines --> — see [source](opening-doors-in-unreal-engine.md)

DoorActor.cpp

```cpp
// Copyright 1998-2022 Epic Games, Inc. All Rights Reserved.

	#include "DoorActor.h"
	#include "Components/BoxComponent.h"

	// Sets default values
	ADoorActor::ADoorActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
```

<!-- truncated: 10 of 64 lines --> — see [source](opening-doors-in-unreal-engine.md)
