# Detect Oculus Rift Guardian System Activation

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/detect-oculus-rift-guardian-system-activation-in-unreal-engine

> Application Version: 5.8

Detecting if the user has activated the Oculus Rift Guardian system.

The Oculus Guardian system is used to display the boundaries of the VR interaction area. As a tracked device approaches the boundaries, the Oculus Runtime automatically provides visual cues notifying the user of this. In the following tutorial we will take a look at how to display the interaction as well as other visual cues to notify the users that one of their devices is outside or are close to going outside the interaction area.

![Image](https://dev.epicgames.com/community/api/documentation/image/9a54af29-ae5f-47ac-a7ba-1285be501e56)

> [!NOTE]
> For the Guardian system to work, you will need to make sure you have set it up using the Oculus App. For more information on how to do this, please see the official [Oculus Guardian System](https://developer.oculus.com/documentation/pcsdk/latest/concepts/dg-guardian-system/) Setup pages.

> [!WARNING]
> It is **NOT** possible nor advisable to disable the Guardian system from inside UE. You can, however, adjust how UE will react to the user getting close to the boundaries.

## Steps

1. To display the Oculus Rift Boundary, we have to know when one of the user's devices is close to it. The node **Is Outer Boundary Displayed** will allow us to do just this but we need a way to check this each tick. For us to be able to do this in UE we will first need to add the following nodes to the Event Graph: | Node Name | Value | | --- | --- | | **Event Tick** | N/A | | **Branch** | N/A | | **Is Outer Boundary Displayed** | N/A | | **Oculus Rift Boundary** | N/A |
2. Once the nodes have been added, we will need to connect them so that the Is Outer Boundary Displayed node is only called when a user's device gets close to the boundary; otherwise, we do not want anything to happen. To achieve this, setup up your Event graph to match the following image: ![Image](https://dev.epicgames.com/community/api/documentation/image/438c08de-54be-4421-bda8-0b53ad6cea58) *Click for full image.*
3. Next, we want to display not only the boundaries that the user setup in the Oculus App but also the square/rectangular interaction area that fits within those boundaries. To do this, we are going to look at all the points within the play area using the **Get Play Area Points** node. Then to determine the size of the square/rectangular interaction we will go through each point using a **For Loop** and at each point, we draw a point and connect each point with a line display this information to the user. To achieve this, setup up your Event graph to match the following image: **drawplayarea** _Blueprint graph snippet:_ ```text BEGIN OBJECT Begin Object Class=K2Node_CallFunction Name="K2Node_CallFunction_175" bIsPureFunc=True FunctionReference=(MemberParent=Class'/Script/OculusRift.OculusRiftBoundaryComponent',MemberName="GetPlayAreaPoints") NodePosX=832 NodePosY=-260 NodeGuid=ED8B9D104C03A3A9BE5248ACB92A9045 CustomProperties Pin (PinId=A893351045D87FA4ACF13DA19AA91AA7,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nOculus Rift Boundary Component Reference",PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'/Script/OculusRift.OculusRiftBoundaryComponent',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.bIsMap=False,PinType.bIsSet=False,PinType.bIsArray=False,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,LinkedTo=(K2Node_VariableGet_85 B683B98F40D442BC4C0F20A33CB8A44E,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,) CustomProperties Pin (PinId=A0ED07004023EA0AA18F56AE3DE49023,PinName="ReturnValue",PinToolTip="Return Value\nArray of Vector s\n\nArray of 3D points (clockwise order) defining play area at floor height Points are returned in Unreal world coordinate space.",Direction="EGPD_Output",PinType.PinCategory="struct",PinType.PinSubCategory="",PinType.PinSubCategoryObject=ScriptStruct'/Script/CoreUObject.Vector',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.bIsMap=False,PinType.bIsSet=False,PinType.bIsArray=True,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,LinkedTo=(K2Node_CallArrayFunction_14 47C5006C4C77AA941F3B1EBFC411B000,K2Node_CallArrayFunction_17 01395B804D226B8004689BA1CD742F72,K2Node_CallArrayFunction_16 01395B804D226B8004689BA1CD742F72,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,) End Object ``` <!-- truncated: 10 of 135 lines --> — see [source](detect-oculus-rift-guardian-system-activation-in-unreal-engine.md) *Click on image to copy Blueprint code.*
4. When that is completed, make sure to connect the For Loop to the True output of the Branch node and do not forget to Compile and Save your Blueprint. When completed your Blueprint Event graph should look like the following image: ![Image](https://dev.epicgames.com/community/api/documentation/image/68ede4bd-64fc-4f84-8f72-8b3c1891ef3e) *Click for full image.*

## End Result

Now, put on your Oculus Rift HMD on, pick up your Touch controllers and launch the project using VR Preview. Once the project launches, slowly move one of the Touch controllers to towards the Guardian boundary. When the Guardian boundary is displayed, you should also see the square/rectangular interaction area being displayed like in the following video.

[Video: 0_rzxgx3l5](https://dev.epicgames.com/community/api/cms/videos/0_rzxgx3l5/embed.html)

## UE Project Downloads

Below you will find a link to where you can download the UE project that was used to create this example.

- [**Oculus Rift Guardian System Example Project**](https://epicgames.box.com/s/s4vvkb2i0ohtice8vtqude6i8ih7hy8i)
