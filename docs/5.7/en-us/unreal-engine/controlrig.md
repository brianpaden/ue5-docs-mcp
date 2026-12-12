# ControlRig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig

> Application Version: 5.8

### Animation

| Node | Description |
| --- | --- |
| [Absolute Time](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AbsoluteTime?application_version=5.8) | Returns the time gone by since the start of the world / the time within sequencer |
| [Curve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Curve?application_version=5.8) | Provides a constant curve to be used for multiple curve evaluations |
| [Delta Time](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DeltaTime?application_version=5.8) | Returns the time gone by from the previous evaluation |
| [Ease](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Ease?application_version=5.8) | Returns the eased version of the input value |
| [EaseType](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EaseType?application_version=5.8) | A constant value of an easing type |
| [Evaluate Curve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EvaluateCurve?application_version=5.8) | Evaluates the provided curve. Values are normalized between 0 and 1 |
| [Frames to Seconds](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FramestoSeconds?application_version=5.8) | Converts frames to seconds based on the current frame rate |
| [Now](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Now?application_version=5.8) | Returns the current time (year, month, day, hour, minute) |
| [Seconds to Frames](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SecondstoFrames?application_version=5.8) | Converts seconds to frames based on the current frame rate |

### Animation Attribute

| Node | Description |
| --- | --- |
| [Get Animation Attribute](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetAnimationAttribute?application_version=5.8) | Get the value of an animation attribute from the skeletal mesh |
| [Set Animation Attribute](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetAnimationAttribute?application_version=5.8) | Modify an animation attribute if one is found, otherwise add a new animation attribute |

### Array

| Node | Description |
| --- | --- |
| [Add](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Add?application_version=5.8) | Adds an element to an array and returns the new element's index. Modifies the input array. |
| [Append](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Append?application_version=5.8) | Appends another array to the main one. Modifies the input array. |
| [At](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/At?application_version=5.8) | Returns an element of an array by index. |
| [Clone](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Clone?application_version=5.8) | Clones an array and returns a duplicate. |
| [Difference](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Difference?application_version=5.8) | Creates a new array containing the difference between the two input arrays. |
| [Find](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Find?application_version=5.8) | Searches a potential element in an array and returns its index. |
| [For Each](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ForEach?application_version=5.8) | Loops over the elements in an array. |
| [Init](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Init?application_version=5.8) | Sets the size of the array, initializing all elements to the given value. Modifies the input array. |
| [Insert](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Insert?application_version=5.8) | Inserts an element into an array at a given index. Modifies the input array. |
| [Intersection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Intersection?application_version=5.8) | Creates a new array containing the intersection between the two input arrays. |
| [IsEmpty](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsEmpty?application_version=5.8) | Returns true if the array is empty |
| [Make Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeArray?application_version=5.8) | Creates a new array from its elements. |
| [Num](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Num?application_version=5.8) | Returns the number of elements of an array |
| [Remove](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Remove?application_version=5.8) | Removes an element from an array by index. Modifies the input array. |
| [Reset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Reset?application_version=5.8) | Removes all elements from an array. Modifies the input array. |
| [Reverse](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Reverse?application_version=5.8) | Reverses the order of the elements of an array. Modifies the input array. |
| [Set At](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetAt?application_version=5.8) | Sets an element of an array by index. Modifies the input array. |
| [Set Num](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetNum?application_version=5.8) | Sets the numbers of elements of an array. Modifies the input array. |
| [Union](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Union?application_version=5.8) | Merges two arrays while ensuring unique elements. Modifies the input array. |

### Collision

| Node | Description |
| --- | --- |
| [Line Trace By Object Types](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LineTraceByObjectTypes?application_version=5.8) | Performs a line trace against the world and return the first blocking hit. |
| [Line Trace By Profile](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LineTraceByProfile?application_version=5.8) | Performs a line trace against the world and return the first blocking hit. |
| [Line Trace By Trace Channel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LineTraceByTraceChannel?application_version=5.8) | Performs a line trace against the world and return the first blocking hit using a specific channel. |
| [Sphere Trace By Object Types](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SphereTraceByObjectTypes?application_version=5.8) | Sweeps a sphere against the world and return the first blocking hit. |
| [Sphere Trace By Profile](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SphereTraceByProfile?application_version=5.8) | Performs a sphere trace against the world and return the first blocking hit. |
| [Sphere Trace By Trace Channel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SphereTraceByTraceChannel?application_version=5.8) | Sweeps a sphere against the world and return the first blocking hit using a specific channel. |

### Constraints

| Node | Description |
| --- | --- |
| [Aim Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AimConstraint?application_version=5.8) | Orients an item such that its aim axis points towards a global target. |
| [Parent Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ParentConstraint?application_version=5.8) | Constrains an item's transform to multiple items' transforms |
| [Parent Constraint Math](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ParentConstraintMath?application_version=5.8) | Computes the output transform by constraining the input transform to multiple parents |
| [Position Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PositionConstraint?application_version=5.8) | Constrains an item's position to multiple items' positions |
| [Rotation Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RotationConstraint?application_version=5.8) | Constrains an item's rotation to multiple items' rotations |
| [Scale Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ScaleConstraint?application_version=5.8) | Constrains an item's scale to multiple items' scales |

### Controls

| Node | Description |
| --- | --- |
| [Get Control Bool](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlBool?application_version=5.8) | GetControlBool is used to retrieve a single Bool from a hierarchy. |
| [Get Control Color](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlColor?application_version=5.8) | GetControlColor is used to retrieve the color of control |
| [Get Control Float](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlFloat?application_version=5.8) | GetControlFloat is used to retrieve a single Float from a hierarchy. |
| [Get Control Integer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlInteger?application_version=5.8) | GetControlInteger is used to retrieve a single Integer from a hierarchy. |
| [Get Control Offset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlOffset?application_version=5.8) | GetControlOffset returns the offset transform of a given control. |
| [Get Control Rotator](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlRotator?application_version=5.8) | GetControlRotator is used to retrieve a single Rotator from a hierarchy. |
| [Get Control Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlTransform?application_version=5.8) | GetControlTransform is used to retrieve a single transform from a hierarchy. |
| [Get Control Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlVector?application_version=5.8) | GetControlVector is used to retrieve a single Vector from a hierarchy, can be used for Controls of type "Position" or "Scale". |
| [Get Control Vector2D](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlVector2D?application_version=5.8) | GetControlVector2D is used to retrieve a single Vector2D from a hierarchy. |
| [Get Control Visibility](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetControlVisibility?application_version=5.8) | GetControlVisibility is used to retrieve the visibility of a control |
| [Get Driven Controls](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetDrivenControls?application_version=5.8) | GetControlDrivenList is used to retrieve the list of affected controls of an indirect control |
| [Get Euler Angles From Animation](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetEulerAnglesFromAnimation?application_version=5.8) | This node provides access to the preferred euler angles provided by Sequencer. |
| [Get Shape Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetShapeTransform?application_version=5.8) | GetShapeTransform is used to retrieve single control's shape transform. |
| [GetAnimationChannel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetAnimationChannel?application_version=5.8) | Get Bool Channel is used to retrieve a control's animation channel value Get Float Channel is used to retrieve a control's animation channel value Get Int Channel is used to retrieve a control's animation channel value Get Vector2D Channel is used to retrieve a control's animation channel value Get Vector Channel is used to retrieve a control's animation channel value Get Rotator Channel is used to retrieve a control's animation channel value Get Transform Channel is used to retrieve a control's animation channel value |
| [GetAnimationChannelFromItem](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetAnimationChannelFromItem?application_version=5.8) | Get Bool Channel is used to retrieve a control's animation channel value Get Float Channel is used to retrieve a control's animation channel value Get Int Channel is used to retrieve a control's animation channel value Get Vector2D Channel is used to retrieve a control's animation channel value Get Vector Channel is used to retrieve a control's animation channel value Get Rotator Channel is used to retrieve a control's animation channel value Get Transform Channel is used to retrieve a control's animation channel value |
| [Set Control Bool](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlBool?application_version=5.8) | SetControlBool is used to perform a change in the hierarchy by setting a single control's bool value. |
| [Set Control Color](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlColor?application_version=5.8) | SetControlColor is used to change the control's color |
| [Set Control Float](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlFloat?application_version=5.8) | SetControlFloat is used to perform a change in the hierarchy by setting a single control's float value. |
| [Set Control Integer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlInteger?application_version=5.8) | SetControlInteger is used to perform a change in the hierarchy by setting a single control's int32 value. |
| [Set Control Rotator](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlRotator?application_version=5.8) | SetControlRotator is used to perform a change in the hierarchy by setting a single control's Rotator value. |
| [Set Control Scale Offset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlScaleOffset?application_version=5.8) | SetControlScaleOffset is used to perform a change in the hierarchy by setting a single control's scale offset. |
| [Set Control Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlVector?application_version=5.8) | SetControlVector is used to perform a change in the hierarchy by setting a single control's Vector value. |
| [Set Control Vector2D](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlVector2D?application_version=5.8) | SetControlVector2D is used to perform a change in the hierarchy by setting a single control's Vector2D value. |
| [Set Control Visibility](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlVisibility?application_version=5.8) | SetControlVisibility is used to change the visibility on a control at runtime |
| [Set Driven Controls](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetDrivenControls?application_version=5.8) | SetControlDrivenList is used to change the list of affected controls of an indirect control |
| [Set Multiple Controls Bool](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetMultipleControlsBool?application_version=5.8) | SetMultiControlBool is used to perform a change in the hierarchy by setting multiple controls' bool value. |
| [Set Shape Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetShapeTransform?application_version=5.8) | SetShapeTransform is used to perform a change in the hierarchy by setting a single control's shape transform. |
| [SetAnimationChannel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetAnimationChannel?application_version=5.8) | Set Bool Channel is used to set a control's animation channel value Set Float Channel is used to set a control's animation channel value Set Int Channel is used to set a control's animation channel value Set Vector2D Channel is used to set a control's animation channel value Set Vector Channel is used to set a control's animation channel value Set Rotator Channel is used to set a control's animation channel value Set Transform Channel is used to set a control's animation channel value |
| [SetAnimationChannelFromItem](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetAnimationChannelFromItem?application_version=5.8) | Set Bool Channel is used to set a control's animation channel value Set Float Channel is used to set a control's animation channel value Set Int Channel is used to set a control's animation channel value Set Vector2D Channel is used to set a control's animation channel value Set Vector Channel is used to set a control's animation channel value Set Rotator Channel is used to set a control's animation channel value Set Transform Channel is used to set a control's animation channel value |
| [SetControlOffset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetControlOffset?application_version=5.8) | SetControlOffset is used to perform a change in the hierarchy by setting a single control's transform. |
| [SetMultiControlValue](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetMultiControlValue?application_version=5.8) | SetMultiControlFloat is used to perform a change in the hierarchy by setting multiple controls' float value. |

### Core

| Node | Description |
| --- | --- |
| [Break](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Break?application_version=5.8) | Decomposes a struct into its elements |
| [Chop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Chop?application_version=5.8) | Returns the left or right most characters from the name chopping the given number of characters from the start or the end Returns the left or right most characters from the string chopping the given number of characters from the start or the end |
| [Concat](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Concat?application_version=5.8) | Concatenates two names together to make a new name Concatenates two strings together to make a new string |
| [Constant](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Constant?application_version=5.8) | Provides a constant value to the graph |
| [Contains](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Contains?application_version=5.8) | Returns true or false if a given name exists in another given name |
| [EndsWith](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EndsWith?application_version=5.8) | Tests whether this name ends with given name Tests whether this string ends with given string |
| [Equals](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Equals?application_version=5.8) | Compares any two values and returns true if they are identical |
| [Make](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Make?application_version=5.8) | Composes a struct out of its elements |
| [Not Equals](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/NotEquals?application_version=5.8) | Compares any two values and returns true if they are not identical |
| [Replace](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Replace?application_version=5.8) | Replace all occurrences of a subname in this name Replace all occurrences of a substring in this string |
| [StartsWith](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/StartsWith?application_version=5.8) | Tests whether this name starts with given name Tests whether this string starts with given string |

### Core|Name

| Node | Description |
| --- | --- |
| [Get Numeric Suffix](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetNumericSuffix?application_version=5.8) | Tests whether this name ends with a numeric suffix |
| [Is None](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsNone?application_version=5.8) | Returns true if this name is none |
| [Is Valid](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsValid?application_version=5.8) | Returns true if this name is valid / is not none |

### Core|String

| Node | Description |
| --- | --- |
| [Find](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Find?application_version=5.8) | Finds a string within another string |
| [Join](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Join?application_version=5.8) | Joins a string into multiple sections given a separator |
| [Left](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Left?application_version=5.8) | Returns the left most characters of a string |
| [Length](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Length?application_version=5.8) | Returns the length of a string |
| [Middle](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Middle?application_version=5.8) | Returns the middle section of a string |
| [Pad Integer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PadInteger?application_version=5.8) | Converts an integer number to a string with padding |
| [Reverse](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Reverse?application_version=5.8) | Returns the reverse of the input string |
| [Right](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Right?application_version=5.8) | Returns the right most characters of a string |
| [Split](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Split?application_version=5.8) | Splits a string into multiple sections given a separator |
| [To Integer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToInteger?application_version=5.8) | Converts a string to an integer |
| [To Lowercase](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToLowercase?application_version=5.8) | Converts the string to lower case |
| [To Uppercase](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToUppercase?application_version=5.8) | Converts the string to upper case |
| [Trim Whitespace](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TrimWhitespace?application_version=5.8) | Trims the whitespace from a string (start and end) |

### Curve

| Node | Description |
| --- | --- |
| [Curve Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CurveExists?application_version=5.8) | CurveExists is used to check whether a curve exists or not. |
| [Get Curve Value](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetCurveValue?application_version=5.8) | GetCurveValue is used to retrieve a single float from a Curve |
| [Set Curve Value](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetCurveValue?application_version=5.8) | SetCurveValue is used to perform a change in the curve container by setting a single Curve value. |
| [Unset Curve Value](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/UnsetCurveValue?application_version=5.8) | UnsetCurveValue is used to perform a change in the curve container by invalidating a single Curve value. |

### Debug

| Node | Description |
| --- | --- |
| [Draw Arc](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawArc?application_version=5.8) | Draws an arc in the viewport, can take in different min and max degrees |
| [Draw Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawBox?application_version=5.8) | Draws a box in the viewport |
| [Draw Hierarchy](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawHierarchy?application_version=5.8) | Draws vectors on each bone in the viewport across the entire hierarchy |
| [Draw Line](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawLine?application_version=5.8) | Draws a line in the viewport given a start and end vector |
| [Draw Line Strip](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawLineStrip?application_version=5.8) | Draws a line strip in the viewport given any number of points |
| [Draw Pose Cache](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawPoseCache?application_version=5.8) | Draws vectors on each bone in the viewport across the entire pose |
| [Draw Rectangle](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawRectangle?application_version=5.8) | Draws a rectangle in the viewport given a transform |
| [Draw Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawTransform?application_version=5.8) | Given a transform, will draw a point, axis, or a box in the viewport |
| [Draw Transform Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawTransformArray?application_version=5.8) | Given a transform array, will draw a point, axis, or a box in the viewport |
| [End Profiling Timer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EndProfilingTimer?application_version=5.8) | Ends an existing profiling timer for debugging, used in conjunction with Start Profiling Timer |
| [Full Body IK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FullBodyIK?application_version=5.8) | Based on a Position Based solver at core, this node can solve multi chains within a root using multi effectors |
| [Start Profiling Timer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/StartProfilingTimer?application_version=5.8) | Starts a profiling timer for debugging, used in conjunction with End Profiling Timer |
| [Visual Debug Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualDebugVector?application_version=5.8) | Debug draw parameters for a Point or Vector given a vector |
| [Visual Log Arrow](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogArrow?application_version=5.8) | Logs arrow - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogBox?application_version=5.8) | Logs box shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Capsule](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogCapsule?application_version=5.8) | Logs capsule shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Circle](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogCircle?application_version=5.8) | Logs circle - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Cone](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogCone?application_version=5.8) | Logs cone shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Cylinder](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogCylinder?application_version=5.8) | Logs cylinder shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Location](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogLocation?application_version=5.8) | Logs location as sphere with given radius - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Oriented Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogOrientedBox?application_version=5.8) | Logs oriented box shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Segment](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogSegment?application_version=5.8) | Logs segment - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Sphere](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogSphere?application_version=5.8) | Logs sphere shape - recording for Visual Logs has to be enabled to record this data |
| [Visual Log Text](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogText?application_version=5.8) | Logs simple text string with Visual Logger - recording for Visual Logs has to be enabled to record this data |
| [Visual Log World Text](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualLogWorldText?application_version=5.8) | Logs world-anchored text label with no carrier shape - recording for Visual Logs has to be enabled to record this data |
| [VisualDebug](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VisualDebug?application_version=5.8) | Debug draw parameters for an Axis given a quaternion Debug draw parameters for an Axis given a transform |

### Deformer Graph

| Node | Description |
| --- | --- |
| [Add Deformer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AddDeformer?application_version=5.8) | Adds a deformer to the Skeletal Mesh Component |

### DynamicHierarchy

| Node | Description |
| --- | --- |
| [Add Spaces](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AddSpaces?application_version=5.8) | Adds available spaces for a given control. This is used for the space switching widget. |
| [Create Parent Relationship](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CreateParentRelationship?application_version=5.8) | Adds a new parent to an element. |
| [Get Parent Weights](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetParentWeights?application_version=5.8) | Returns the item's parents' weights |
| [Get Shape Settings](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetShapeSettings?application_version=5.8) | Retrieves the shape settings of a control |
| [Import Skeleton](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ImportSkeleton?application_version=5.8) | Imports all bones (and curves) from the currently assigned skeleton. |
| [Remove Item](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RemoveItem?application_version=5.8) | Removes an element from the hierarchy Note: This node only runs as part of the construction event. |
| [Reset Hierarchy](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ResetHierarchy?application_version=5.8) | Removes all elements from the hierarchy Note: This node only runs as part of the construction event. |
| [Set Channel Hosts](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetChannelHosts?application_version=5.8) | Allows an animation channel to be hosted by multiple controls |
| [Set Default Parent](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetDefaultParent?application_version=5.8) | Changes the default parent for an item - this removes all other current parents. |
| [Set Parent Weights](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetParentWeights?application_version=5.8) | Sets the item's parents' weights |
| [Set Shape Settings](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetShapeSettings?application_version=5.8) | Changes the shape settings of a control Note: This node only runs as part of the construction event. |
| [Spawn Bone](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnBone?application_version=5.8) | Adds a new bone to the hierarchy Note: This node only runs as part of the construction event. |
| [Spawn Integer Animation Channel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnIntegerAnimationChannel?application_version=5.8) | Adds a new animation channel to the hierarchy Note: This node only runs as part of the construction event. |
| [Spawn Null](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnNull?application_version=5.8) | Adds a new null to the hierarchy Note: This node only runs as part of the construction event. |
| [Spawn Socket](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnSocket?application_version=5.8) | Adds a new socket to the hierarchy Note: This node only runs as part of the construction event. |
| [SpawnAnimationChannel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnAnimationChannel?application_version=5.8) | Adds a new animation channel to the hierarchy Note: This node only runs as part of the construction event. |
| [SpawnControl](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnControl?application_version=5.8) | Adds a new control to the hierarchy Note: This node only runs as part of the construction event. |
| [SpawnScaleAnimationChannel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnScaleAnimationChannel?application_version=5.8) | Adds a new animation channel to the hierarchy Note: This node only runs as part of the construction event. |
| [Switch Parent](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SwitchParent?application_version=5.8) | Switches an element to a new parent. |

### Enum

| Node | Description |
| --- | --- |
| [Cast](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cast?application_version=5.8) | Casts from enum to int |
| [Cast](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cast?application_version=5.8) | Casts from int to enum |

### Events

| Node | Description |
| --- | --- |
| [Backwards Solve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BackwardsSolve?application_version=5.8) | Event for driving elements based off the skeleton hierarchy |
| [Connector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Connector?application_version=5.8) | Event for filtering connection candidates |
| [Construction Event](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ConstructionEvent?application_version=5.8) | Event to create / configure elements before any other event |
| [Forwards Solve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ForwardsSolve?application_version=5.8) | Event for driving the skeleton hierarchy with variables and rig elements |
| [Interaction](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Interaction?application_version=5.8) | Event for executing logic during an interaction |
| [Post Construction](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PostConstruction?application_version=5.8) | Event to further configure elements. Runs after the Construction Event |
| [Post Forwards Solve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PostForwardsSolve?application_version=5.8) | Event always executed after the forward solve |
| [Pre Forwards Solve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PreForwardsSolve?application_version=5.8) | Event always executed before the forward solve |
| [User Defined Event](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/UserDefinedEvent?application_version=5.8) | User Defined Event for running custom logic |

### Execution

| Node | Description |
| --- | --- |
| [Branch](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Branch?application_version=5.8) | Executes either the True or False branch based on the condition |
| [Break From Loop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BreakFromLoop?application_version=5.8) | Breaks out of the enclosing For Loop or For Each loop at the end of the current iteration. |
| [Continue Loop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ContinueLoop?application_version=5.8) | Skips the remaining body nodes of the current loop iteration and re-enters the enclosing For Loop or For Each loop at the next iteration. |
| [For Loop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ForLoop?application_version=5.8) | Given a count, execute iteratively until the count is up |
| [Get Interaction](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetInteraction?application_version=5.8) | Returns true if the Control Rig is being interacted |
| [If](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/If?application_version=5.8) | Chooses between two values based on a condition |
| [Is Asset Editor Open](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsAssetEditorOpen?application_version=5.8) | Returns true if a graph is run with its asset editor open. |
| [Run Once](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RunOnce?application_version=5.8) | Executes the Once branch only once |
| [Select](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Select?application_version=5.8) | Pick from a list of values based on an integer index |
| [Sequence](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Sequence?application_version=5.8) | Allows for a single execution pulse to trigger a series of events in order. |
| [Switch](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Switch?application_version=5.8) | Run a branch based on an integer index |
| [Switch Enum](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SwitchEnum?application_version=5.8) | Run a branch based on an enum index |
| [Timer](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Timer?application_version=5.8) | Executes the output branches based on a timer |

### Hierarchy

| Node | Description |
| --- | --- |
| [Add Multiple Tags](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AddMultipleTags?application_version=5.8) | Sets multiple tags on an item |
| [Add Tag](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AddTag?application_version=5.8) | Sets a single tag on an item |
| [Aim](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Aim?application_version=5.8) | Aligns the rotation of a primary and secondary axis of an item to a global target. |
| [Aim Math](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AimMath?application_version=5.8) | Outputs an aligned transform of a primary and secondary axis of an input transform to a world target. |
| [Basic FABRIK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BasicFABRIK?application_version=5.8) | The FABRIK solver can solve N-Bone chains using the Forward and Backward Reaching Inverse Kinematics algorithm. |
| [Basic IK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BasicIK?application_version=5.8) | Solves the two bone IK given two bones. Note: This node operates in world space! |
| [Basic IK Positions](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BasicIKPositions?application_version=5.8) | Solves the two bone IK given positions Note: This node operates in world space! |
| [Basic IK Transforms](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BasicIKTransforms?application_version=5.8) | Solves the two bone IK given transforms Note: This node operates in world space! |
| [CCDIK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CCDIK?application_version=5.8) | The CCDIK solver can solve N-Bone chains using the Cyclic Coordinate Descent Inverse Kinematics algorithm. |
| [Chain Info](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ChainInfo?application_version=5.8) | Retrieves various pieces of info about an interpolated transform hierarchy from an rig element item list |
| [Distribute Rotation](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DistributeRotation?application_version=5.8) | Distributes rotations provided across a array of items. |
| [Filter Items by Tags](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FilterItemsbyTags?application_version=5.8) | Filters an item array by a list of tags |
| [Find Closest Item](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FindClosestItem?application_version=5.8) | Returns the item with the closest distance to the provided point in global space. |
| [Find Items with Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FindItemswithMetadata?application_version=5.8) | Returns all items containing a specific set of metadata |
| [Find Items with multiple Tags](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FindItemswithmultipleTags?application_version=5.8) | Returns all items with a specific set of tags |
| [Find Items with Tag](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FindItemswithTag?application_version=5.8) | Returns all items with a specific tag |
| [From World](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromWorld?application_version=5.8) | Converts a transform from world space to rig (global) space Converts a position / location from world space to rig (global) space Converts a rotation from world space to rig (global) space |
| [Get All](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetAll?application_version=5.8) | Creates an item array for all elements given the filter. |
| [Get Chain](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetChain?application_version=5.8) | Returns a chain between two items |
| [Get Children](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetChildren?application_version=5.8) | Creates an item array based on the direct or recursive children of a provided parent item. |
| [Get Component](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetComponent?application_version=5.8) | Retrieves the content of a component by its key from the hierarchy |
| [Get Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetMetadata?application_version=5.8) | Gets some metadata for the provided item |
| [Get Module Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetModuleMetadata?application_version=5.8) | Returns some metadata on a given module |
| [Get Parent](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetParent?application_version=5.8) | Returns the item's parent |
| [Get Parents](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetParents?application_version=5.8) | Returns the item's parents |
| [Get Siblings](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetSiblings?application_version=5.8) | Returns the item's siblings |
| [Get Tags](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetTags?application_version=5.8) | Returns the metadata tags on an item |
| [Has Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/HasMetadata?application_version=5.8) | Returns true if a given item in the hierarchy has a specific set of metadata |
| [Has Multiple Tags](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/HasMultipleTags?application_version=5.8) | Returns true if a given item in the hierarchy has all of the provided tags |
| [Has Tag](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/HasTag?application_version=5.8) | Returns true if a given item in the hierarchy has a specific tag stored in the metadata |
| [IK Rig](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IKRig?application_version=5.8) | Supply an IK Rig asset and provide goal transforms to run IK on the skeleton. |
| [Item](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Item?application_version=5.8) | The Item node is used to share a specific item across the graph |
| [Multi Effector FABRIK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MultiEffectorFABRIK?application_version=5.8) | The FABRIK solver can solve multi chains within a root using multi effectors the Forward and Backward Reaching Inverse Kinematics algorithm. |
| [Project to new Parent](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ProjecttonewParent?application_version=5.8) | Gets the relative offset between the child and the old parent, then multiplies by new parent's transform. |
| [Remove All Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RemoveAllMetadata?application_version=5.8) | Removes an existing metadata field from an item |
| [Remove Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RemoveMetadata?application_version=5.8) | Removes an existing metadata field from an item |
| [Remove Tag](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RemoveTag?application_version=5.8) | Removes a tag from an item |
| [Send Event](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SendEvent?application_version=5.8) | SendEvent is used to notify the engine / editor of a change that happened within the Control Rig. |
| [Set Component](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetComponent?application_version=5.8) | Set the content of a component |
| [Set Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetMetadata?application_version=5.8) | Sets some metadata for the provided item |
| [Set Module Metadata](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetModuleMetadata?application_version=5.8) | Sets metadata on the module |
| [Slide Chain](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SlideChain?application_version=5.8) | Slides an existing chain along itself with control over extrapolation. |
| [Spawn Component](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnComponent?application_version=5.8) | Adds a component under an element in the hierarchy |
| [Spherical Pose Reader](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SphericalPoseReader?application_version=5.8) | Outputs a float value between 0-1 based off of the driver item's rotation in a specified region. |
| [Spring IK](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpringIK?application_version=5.8) | The Spring IK solver uses a verlet integrator to perform an IK solve. |
| [To World](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToWorld?application_version=5.8) | Converts a transform from rig (global) space to world space Converts a position / location from rig (global) space to world space Converts a rotation from rig (global) space to world space |
| [Two Bone IK Off Plane](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TwoBoneIKOffPlane?application_version=5.8) | Two Bone IK Off Plane |

### Items

| Node | Description |
| --- | --- |
| [Get Parent Indices](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetParentIndices?application_version=5.8) | Returns an array of relative parent indices for each item. |
| [Item Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ItemExists?application_version=5.8) | Returns true or false if a given item exists |
| [Item Name Search](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ItemNameSearch?application_version=5.8) | Creates an item array based on a name search. The name search is case sensitive. |
| [Item Replace](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ItemReplace?application_version=5.8) | Replaces the text within the name of the item |
| [Item Type Equals](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ItemTypeEquals?application_version=5.8) | Returns true if the two items' types are equal |
| [Item Type Not Equals](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ItemTypeNotEquals?application_version=5.8) | Returns true if the two items types are not equal |
| [Replace Items](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ReplaceItems?application_version=5.8) | Replaces all names within the item array |

### Items|Collections

| Node | Description |
| --- | --- |
| [Collection from Items](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CollectionfromItems?application_version=5.8) | Returns a collection provided a specific array of items. |
| [Get Items from Collection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetItemsfromCollection?application_version=5.8) | Returns an array of items provided a collection |

### Live Link

| Node | Description |
| --- | --- |
| [Evaluate Live Link Frame (Animation)](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EvaluateLiveLinkFrameAnimation?application_version=5.8) | Evaluate current Live Link Animation associated with supplied subject |
| [Evaluate Live Link Frame (Transform)](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/EvaluateLiveLinkFrameTransform?application_version=5.8) | Evaluate current Live Link Transform associated with supplied subject |
| [Get Basic Live Link Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetBasicLiveLinkData?application_version=5.8) | Evaluate current Live Link Basic float property data associated with supplied subject |
| [Get Live Link Input Device Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetLiveLinkInputDeviceData?application_version=5.8) | A node to evaluate a live link input device value |
| [Get Parameter Value By Name](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetParameterValueByName?application_version=5.8) | Get the parameter value with supplied subject frame |
| [Get Transform By Name](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetTransformByName?application_version=5.8) | Get the transform value with supplied subject frame |

### Math

| Node | Description |
| --- | --- |
| [Absolute](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Absolute?application_version=5.8) | Returns the absolute (positive) value |
| [Acos](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Acos?application_version=5.8) | Returns the inverse cosine value (in radians between 0 and pi) of the given value |
| [Add](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Add?application_version=5.8) | Returns the sum of the two values |
| [ArrayAverage](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ArrayAverage?application_version=5.8) | Returns the average of the given array |
| [ArraySum](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ArraySum?application_version=5.8) | Returns the sum of the given array |
| [Asin](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Asin?application_version=5.8) | Returns the inverse sine value (in radians between -pi/2 and pi/2) of the given value |
| [Atan](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Atan?application_version=5.8) | Returns the inverse tangent value (in radians between -pi/2 and pi/2) of the given value |
| [Atan2](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Atan2?application_version=5.8) | Returns the inverse tangent value (in radians between -pi and pi) of A/B, using the signs of A and B to determine the correct quadrant. |
| [Ceiling](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Ceiling?application_version=5.8) | Returns the closest higher full number (integer) of the value |
| [Clamp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Clamp?application_version=5.8) | Clamps the given value within the range provided by minimum and maximum Clamps the given value within the range provided by minimum and maximum for each component |
| [ClampSpatially](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ClampSpatially?application_version=5.8) | Clamps a transform's position using a plane collision, cylindric collision or spherical collision. |
| [Cos](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cos?application_version=5.8) | Returns the trigonometric cosine value of the given angle (in radians) |
| [Degrees](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Degrees?application_version=5.8) | Returns the degrees of a given value in radians |
| [Divide](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Divide?application_version=5.8) | Returns the division of the two values |
| [E](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/E?application_version=5.8) | Returns E |
| [Exponential](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Exponential?application_version=5.8) | Computes the base-e exponential of the given value |
| [Floor](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Floor?application_version=5.8) | Returns the closest lower full number (integer) of the value |
| [Greater](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Greater?application_version=5.8) | Returns true if the value A is greater than B |
| [GreaterEqual](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GreaterEqual?application_version=5.8) | Returns true if the value A is greater than or equal to B |
| [HalfPi](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/HalfPi?application_version=5.8) | Returns PI \* 0.5 |
| [Interpolate](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Interpolate?application_version=5.8) | Linearly interpolates between A and B using the ratio T Performs a spherical interpolation of the quaternions A and B based on the blend value T. |
| [Inverse](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Inverse?application_version=5.8) | Returns the inverse value Returns the negative value Returns the inverted transform of the input |
| [IsNearlyEqual](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsNearlyEqual?application_version=5.8) | Returns true if the value A is almost equal to B Returns true if value A is within a tolerance (in each component) of B |
| [IsNearlyZero](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsNearlyZero?application_version=5.8) | Returns true if the value is nearly zero Returns true if each component of the value is within a tolerance of zero |
| [LawOfCosine](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LawOfCosine?application_version=5.8) | Computes the angles alpha, beta and gamma (in radians) between the three sides A, B and C |
| [Less](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Less?application_version=5.8) | Returns true if the value A is less than B |
| [LessEqual](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LessEqual?application_version=5.8) | Returns true if the value A is less than or equal to B |
| [Magnitude](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Magnitude?application_version=5.8) | Computes the magnitude/length of various input types, returning a float result. |
| [Make Absolute](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeAbsolute?application_version=5.8) | Returns the absolute global rotation within a parent's rotation Returns the absolute global transform within a parent's transform Returns the absolute global vector within a parent's vector |
| [Make Relative](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeRelative?application_version=5.8) | Returns the relative local rotation within a parent's rotation Returns the relative local transform within a parent's transform Returns the relative local vector within a parent's vector |
| [Maximum](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Maximum?application_version=5.8) | Returns the larger of the two values Returns the larger of the two values each component |
| [Minimum](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Minimum?application_version=5.8) | Returns the smaller of the two values Returns the smaller of the two values for each component |
| [Mirror](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Mirror?application_version=5.8) | Mirror a rotation about a central transform. |
| [Modulo](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Modulo?application_version=5.8) | Returns the modulo of the two values |
| [Multiply](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Multiply?application_version=5.8) | Returns the product of the two values |
| [Negate](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Negate?application_version=5.8) | Returns the negative value |
| [OneMinus](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/OneMinus?application_version=5.8) | Returns one minus the input value (1 - x). |
| [Pi](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Pi?application_version=5.8) | Returns PI |
| [Power](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Power?application_version=5.8) | Returns the value of A raised to the power of B. |
| [Radians](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Radians?application_version=5.8) | Returns the radians of a given value in degrees |
| [Remap](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Remap?application_version=5.8) | Remaps the given value from a source range to a target range. |
| [Rotate Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RotateVector?application_version=5.8) | Rotates a given vector by the quaternion Rotates a given vector (direction) by the transform |
| [Round](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Round?application_version=5.8) | Returns the rounded value of the given double number Returns the rounded value of the given float number |
| [Scale](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Scale?application_version=5.8) | Scales a quaternion's angle Returns the product of the vector and the float value |
| [Sign](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Sign?application_version=5.8) | Returns the sign of the value (+1 for >= 0.0, -1 for < 0.0) Returns the sign of the value (+1 for >= 0.f, -1 for < 0.f) Returns the sign of the value (+1 for >= 0, -1 for < 0) Returns the sign of the value (+1 for >= FVector(0.f, 0.f, 0.f), -1 for < 0.f) for each component |
| [Sin](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Sin?application_version=5.8) | Returns the trigonometric sine value of the given angle (in radians) |
| [Sqrt](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Sqrt?application_version=5.8) | Returns the square root of the given value |
| [Subtract](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Subtract?application_version=5.8) | Returns the difference of the two values |
| [Tan](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Tan?application_version=5.8) | Returns the trigonometric tangent value of the given angle (in radians) |
| [ToVectors](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToVectors?application_version=5.8) | Retrieves the forward, right and up vectors of a quaternion Retrieves the forward, right and up vectors of a transform's quaternion |
| [TwoPi](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TwoPi?application_version=5.8) | Returns PI \* 2.0 |
| [Unit](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Unit?application_version=5.8) | Returns the normalized quaternion Returns the normalized value |
| [Wrap](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Wrap?application_version=5.8) | Wraps the given value to be within minimum and maximum, inclusive When the value can wrap to both Min and Max, it will wrap to Min if it lies below the range and wrap to Max if it is above the range. |

### Math|Boolean

| Node | Description |
| --- | --- |
| [All](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/All?application_version=5.8) | Returns true if all the items in the array are true |
| [And](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/And?application_version=5.8) | Returns true if both conditions are true |
| [Any](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Any?application_version=5.8) | Returns true if any item in the array is true |
| [False](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/False?application_version=5.8) | Returns false |
| [FlipFlop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FlipFlop?application_version=5.8) | Returns true and false as a sequence. |
| [Nand](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Nand?application_version=5.8) | Returns false if both conditions are true |
| [Not](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Not?application_version=5.8) | Returns true if the condition is false |
| [Once](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Once?application_version=5.8) | Returns true once the first time this node is hit |
| [Or](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Or?application_version=5.8) | Returns true if one of the conditions is true |
| [Toggled](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Toggled?application_version=5.8) | Returns true if the value has changed from the last run |
| [True](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/True?application_version=5.8) | Returns true |

### Math|Box

| Node | Description |
| --- | --- |
| [Box from Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/BoxfromArray?application_version=5.8) | Returns bounding box of the given array of positions |
| [Expand Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ExpandBox?application_version=5.8) | Expands the size of the box by a given amount |
| [Get Box Center](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetBoxCenter?application_version=5.8) | Returns the center of a bounding box |
| [Get Box Size](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetBoxSize?application_version=5.8) | Returns the size of a bounding box |
| [Get Box Volume](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetBoxVolume?application_version=5.8) | Returns the volume of a given box |
| [Get Distance to Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetDistancetoBox?application_version=5.8) | Returns the distance to a given box |
| [Is Box Valid](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsBoxValid?application_version=5.8) | Returns true if the box has any content / is valid |
| [Is Inside Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsInsideBox?application_version=5.8) | Returns true if a point is inside a given box |
| [Move Box To](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MoveBoxTo?application_version=5.8) | Moves the center of the box to a new location |
| [Shift Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ShiftBox?application_version=5.8) | Move the box by a certain amount |
| [Transform Box](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformBox?application_version=5.8) | Transforms the box by a given transform |

### Math|Color

| Node | Description |
| --- | --- |
| [Interpolate using HSV](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/InterpolateusingHSV?application_version=5.8) | Linearly interpolates between A and B using the ratio T in HSV color space |

### Math|Damp

| Node | Description |
| --- | --- |
| [Critical Spring Damp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CriticalSpringDamp?application_version=5.8) | Damps a float using a spring damper Damps a vector using a spring damper Damps a quaternion using a spring damper |
| [Damp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Damp?application_version=5.8) | Damps a float value using exponential decay damping Damps a vector value using exponential decay damping Damps a quaternion value using exponential decay damping |

### Math|Int

| Node | Description |
| --- | --- |
| [Int to Name](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/InttoName?application_version=5.8) | Converts an integer to a string Converts an integer to a name |

### Math|Matrix

| Node | Description |
| --- | --- |
| [From Vectors](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromVectors?application_version=5.8) | Makes a matrix from its vectors |
| [To Vectors](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToVectors?application_version=5.8) | Converts the matrix to its vectors |

### Math|Noise

| Node | Description |
| --- | --- |
| [Noise](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Noise?application_version=5.8) | Generates a float through a noise fluctuation process between a min and a max through speed Generates a double through a noise fluctuation process between a min and a max through speed Generates a vector through a noise fluctuation process between a min and a max through speed |

### Math|Quaternion

| Node | Description |
| --- | --- |
| [Axis](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Axis?application_version=5.8) | Extracts an axis from a quaternion rotation |
| [Dot](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Dot?application_version=5.8) | Returns the dot product between two quaternions |
| [From Axis And Angle](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromAxisAndAngle?application_version=5.8) | Makes a quaternion from an axis and an angle in radians |
| [From Euler](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromEuler?application_version=5.8) | Makes a quaternion from euler values in degrees |
| [From Two Vectors](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromTwoVectors?application_version=5.8) | Makes a quaternion from two vectors, representing the shortest rotation between the two vectors. |
| [Make Quat](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeQuat?application_version=5.8) | Makes a quaternion from its components |
| [Rotation From X Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RotationFromXVector?application_version=5.8) | Return the Quaternion orientation corresponding to the direction in which the vector points. |
| [Rotation Order](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RotationOrder?application_version=5.8) | Enum of possible rotation orders |
| [To Axis And Angle](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToAxisAndAngle?application_version=5.8) | Retrieves the axis and angle of a quaternion in radians |
| [To Euler](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToEuler?application_version=5.8) | Retrieves the euler angles in degrees |
| [To Swing & Twist](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToSwing&Twist?application_version=5.8) | Computes the swing and twist components of a quaternion |

### Math|Random

| Node | Description |
| --- | --- |
| [Random](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Random?application_version=5.8) | Generates a random integer between a min and a max (inclusive) Generates a random float between a min and a max Generates a random vector between a min and a max |

### Math|Ray

| Node | Description |
| --- | --- |
| [GetAt](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetAt?application_version=5.8) | Returns the position on a ray |
| [Intersect Plane](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IntersectPlane?application_version=5.8) | Returns the closest point intersection of a ray with a plane |
| [Intersect Ray](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IntersectRay?application_version=5.8) | Returns the closest point intersection of a ray with another ray |
| [Transform Ray](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformRay?application_version=5.8) | Transforms a ray |

### Math|RBF Interpolation

| Node | Description |
| --- | --- |
| [RBF Quaternion](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RBFQuaternion?application_version=5.8) | A RBF interpolator from quaternion to float A RBF interpolator from quaternion to vector A RBF interpolator from quaternion to color A RBF interpolator from quaternion to quaternion A RBF interpolator from quaternion to transform |
| [RBF Vector](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RBFVector?application_version=5.8) | A RBF interpolator from vector to float A RBF interpolator from vector to vector A RBF interpolator from vector to color A RBF interpolator from vector to quaternion A RBF interpolator from vector to transform |

### Math|Transform

| Node | Description |
| --- | --- |
| [Make Transform Array Relative](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeTransformArrayRelative?application_version=5.8) | Treats the provided transforms as a chain with global / local transforms, and projects each transform into the target space. |
| [Transform Array to SRT](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformArraytoSRT?application_version=5.8) | Decomposes a Transform Array to its components. |
| [Transform from SRT](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformfromSRT?application_version=5.8) | Composes a Transform (and Euler Transform) from its components. |
| [Transform Location](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformLocation?application_version=5.8) | Multiplies a given vector (location) by the transform |

### Math|Vector

| Node | Description |
| --- | --- |
| [Angle Between](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AngleBetween?application_version=5.8) | Returns the angle between two vectors in radians |
| [Ceiling](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Ceiling?application_version=5.8) | Returns the closest higher full number (integer) of the value for each component |
| [ClampLength](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ClampLength?application_version=5.8) | Clamps the length of a given vector between a minimum and maximum |
| [Cross](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cross?application_version=5.8) | Returns the cross product between two vectors |
| [Distance Between](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DistanceBetween?application_version=5.8) | Returns the distance from A to B |
| [Distance To Plane](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DistanceToPlane?application_version=5.8) | Find the point on the plane that is closest to the given point and the distance between them. |
| [Dot](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Dot?application_version=5.8) | Returns the dot product between two vectors |
| [Floor](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Floor?application_version=5.8) | Returns the closest lower full number (integer) of the value for each component |
| [Intersect Plane](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IntersectPlane?application_version=5.8) | Intersects a plane with a vector given a start and direction |
| [Length](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Length?application_version=5.8) | Returns the length of the vector |
| [Length Squared](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/LengthSquared?application_version=5.8) | Returns the squared length of the vector |
| [Mirror on Normal](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MirroronNormal?application_version=5.8) | Mirror a vector about a normal vector. |
| [Orthogonal](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Orthogonal?application_version=5.8) | Returns true if the two vectors are orthogonal |
| [Parallel](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Parallel?application_version=5.8) | Returns true if the two vectors are parallel |
| [Round](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Round?application_version=5.8) | Returns the closest full number (integer) of the value for each component |
| [SetLength](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetLength?application_version=5.8) | Sets the length of a given vector |

### Modules

| Node | Description |
| --- | --- |
| [Discard Matches](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DiscardMatches?application_version=5.8) | Discards matches during a connector event |
| [Get Array Connection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetArrayConnection?application_version=5.8) | Returns the resolved array of items of the connector. |
| [Get Candidates](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetCandidates?application_version=5.8) | Returns the connection candidates for one connector |
| [Get Connection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetConnection?application_version=5.8) | Returns the resolved item of the connector. |
| [Get Item Module](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetItemModule?application_version=5.8) | Returns the namespace of a given item. |
| [Get Items In Module](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetItemsInModule?application_version=5.8) | Returns all items (based on a filter) in the current module. |
| [Get Module Name](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetModuleName?application_version=5.8) | Returns the name of the current module instance. |
| [Is In Current Module](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsInCurrentModule?application_version=5.8) | Returns true if the given item has been created by this module. |
| [Set Default Match](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetDefaultMatch?application_version=5.8) | Set default match during a connector event Set default matches for an array of connectors during a connector event |

### Object

| Node | Description |
| --- | --- |
| [Cast](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cast?application_version=5.8) | Casts between object types |

### Pose Cache

| Node | Description |
| --- | --- |
| [Apply Pose Cache](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ApplyPoseCache?application_version=5.8) | Sets the hierarchy's pose |
| [Create Pose Cache](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CreatePoseCache?application_version=5.8) | Creates the hierarchy's pose |
| [For Each Pose Cache Element](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ForEachPoseCacheElement?application_version=5.8) | Given a pose, execute iteratively across all items in the pose |
| [Get Pose Cache](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCache?application_version=5.8) | Returns the hierarchy's pose |
| [Get Pose Cache Curve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCacheCurve?application_version=5.8) | Returns the hierarchy's pose curve value |
| [Get Pose Cache Delta](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCacheDelta?application_version=5.8) | Compares two pose caches and compares their values. |
| [Get Pose Cache Items](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCacheItems?application_version=5.8) | Returns the items in the hierarchy pose |
| [Get Pose Cache Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCacheTransform?application_version=5.8) | Returns the hierarchy's pose transform |
| [Get Pose Cache Transform Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCacheTransformArray?application_version=5.8) | Returns an array of transforms from a given hierarchy pose |
| [Is Pose Cache Empty](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsPoseCacheEmpty?application_version=5.8) | Returns true if the hierarchy pose is empty (has no items) |

### PoseAsset

| Node | Description |
| --- | --- |
| [Apply Active Poses](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ApplyActivePoses?application_version=5.8) | Applies all poses to the hierarchy. |
| [Apply Multiple Poses](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ApplyMultiplePoses?application_version=5.8) | Applies multiple poses to the hierarchy. |
| [Contains Pose](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ContainsPose?application_version=5.8) | Returns true if the given pose asset contains a pose base on its name |
| [Get Active Poses](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetActivePoses?application_version=5.8) | Returns all active poses given the current weights of the curves and the option items mask |
| [Get Combined Pose](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetCombinedPose?application_version=5.8) | Returns the transforms and curve values of a set of poses |
| [Get Pose Bone Index](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseBoneIndex?application_version=5.8) | Returns the index of a bone track based on the bone name |
| [Get Pose Bone Names](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseBoneNames?application_version=5.8) | Returns the names of the bone tracks stored in the pose asset |
| [Get Pose Cache](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCache?application_version=5.8) | Returns a pose from a pose asset as a rig pose |
| [Get Pose Curve Names](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseCurveNames?application_version=5.8) | Returns the names of the curves stored in the pose asset |
| [Get Pose Influences](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseInfluences?application_version=5.8) | Returns the keys of the influenced items for a given pose in the pose asset |
| [Get Pose Names](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPoseNames?application_version=5.8) | Returns all the names of the poses contained in a pose asset |
| [Has Root Motion](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/HasRootMotion?application_version=5.8) | Returns true if the given pose asset has root motion |
| [Is Additive](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/IsAdditive?application_version=5.8) | Returns true if the given pose asset is additive |

### RigLogic

| Node | Description |
| --- | --- |
| [RigLogic](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RigLogic?application_version=5.8) | RigLogic is used to translate control input curves into bone transforms and values for blend shape and animated map multiplier curves |

### RigPhysics

| Node | Description |
| --- | --- |
| [Add Force](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AddForce?application_version=5.8) | This will add a force (or impulse, torque, velocity change etc) to the body. |
| [Calculate Physics Collision](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CalculatePhysicsCollision?application_version=5.8) | Discards any existing collision data and replaces it with a shape based on the joint positions. |
| [Disable Collision Between](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DisableCollisionBetween?application_version=5.8) | Disables collision between two bodies. |
| [Get Physics Body Angular Velocity](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyAngularVelocity?application_version=5.8) | Retrieves the current centre of mass angular velocity of the body. |
| [Get Physics Body CoM Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyCoMTransform?application_version=5.8) | Retrieves the current simulation centre of mass transform of the body. |
| [Get Physics Body Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyExists?application_version=5.8) | Indicates whether the component exists and is a Physics Body |
| [Get Physics Body Linear Velocity](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyLinearVelocity?application_version=5.8) | Retrieves the current centre of mass linear velocity of the body. |
| [Get Physics Body Point Velocity](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyPointVelocity?application_version=5.8) | Retrieves the current linear velocity of the body at a point in space. |
| [Get Physics Body Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsBodyTransform?application_version=5.8) | Retrieves the current simulation transform of the body. |
| [Get Physics Control Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsControlData?application_version=5.8) | Gets the control data for a physics control |
| [Get Physics Control Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsControlExists?application_version=5.8) | Indicates whether the component exists and is a Physics Control |
| [Get Physics Joint Drive Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsJointDriveProperties?application_version=5.8) | Gets the joint drive for a physics joint component |
| [Get Physics Joint Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsJointExists?application_version=5.8) | Indicates whether the component exists and is a Physics Joint |
| [Get Physics Joint Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsJointProperties?application_version=5.8) | Gets the joint data for a physics joint component |
| [Get Physics Solver Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsSolverExists?application_version=5.8) | Indicates whether the component exists and is a Physics Solver |
| [Get Physics Solver Space Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsSolverSpaceData?application_version=5.8) | Retrieves the simulation space data that were generated during the simulation step, so the values returned will relate to the previous update if the solver has not yet been stepped. |
| [Get Physics Solver Space Motion](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsSolverSpaceMotion?application_version=5.8) | Gets the solver's simulation space motion settings. |
| [Get Physics Solver Teleport Detection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetPhysicsSolverTeleportDetection?application_version=5.8) | Gets the solver's teleport-detection thresholds. |
| [Import Collision From Physics Asset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ImportCollisionFromPhysicsAsset?application_version=5.8) | Imports/creates bones from the physics asset and creates collision for them. |
| [Instantiate From Physics Asset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/InstantiateFromPhysicsAsset?application_version=5.8) | Creates multiple physics components based on the supplied physics asset. |
| [Instantiate physics](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Instantiatephysics?application_version=5.8) | Instantiates all the objects in the physics world. |
| [Make Articulation Drive Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeArticulationDriveData?application_version=5.8) | Helper to simplify creation of drive data for a typical articulation (i.e. no linear drive, but with an angular drive) |
| [Make Articulation Joint Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeArticulationJointData?application_version=5.8) | Helper to simplify creation of joint data for a typical articulation (i.e. locked linear motion, but with an angular limit) |
| [Make Drive Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/MakeDriveData?application_version=5.8) | Helper to simplify creation of drive data |
| [Remove Force](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/RemoveForce?application_version=5.8) | Removes all force records (assuming they hasn't been applied yet) with the given Name on the Body component. |
| [Set Physics Body Collision Mode](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyCollisionMode?application_version=5.8) | Sets what collision mode is used for this body |
| [Set Physics Body Collision Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyCollisionProperties?application_version=5.8) | Sets the collision for a physics component body. |
| [Set Physics Body Damping](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyDamping?application_version=5.8) | Sets the linear and angular damping on the body. |
| [Set Physics Body Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyData?application_version=5.8) | Sets all the data on a body - but in a sparse way so you can decide which parameters get applied. |
| [Set Physics Body Dynamics Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyDynamicsProperties?application_version=5.8) | Sets the mass etc for a physics component body. |
| [Set Physics Body Enable CCD](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyEnableCCD?application_version=5.8) | Enable/disable CCD. |
| [Set Physics Body Gravity Multiplier](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyGravityMultiplier?application_version=5.8) | Sets the multiplier on gravity that should be applied to the body. |
| [Set Physics Body Include In Checks For Reset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyIncludeInChecksForReset?application_version=5.8) | Sets whether this body should be included in checks for resetting physics on the whole rig. |
| [Set Physics Body Kinematic Target](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyKinematicTarget?application_version=5.8) | Sets the kinematic target for a body - note that this won't actually make the body kinematic |
| [Set Physics Body Kinematic Target Space](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyKinematicTargetSpace?application_version=5.8) | Sets the kinematic target space for a body - note that this won't actually make the body kinematic |
| [Set Physics Body Material](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyMaterial?application_version=5.8) | Applies the material settings to all the collision shapes. |
| [Set Physics Body Movement Mode](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyMovementMode?application_version=5.8) | Sets the movement mode for this body. |
| [Set Physics Body Physics Blend Weight](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyPhysicsBlendWeight?application_version=5.8) | Controls the amount that the simulation is blended back into the target bones. |
| [Set Physics Body Solver Settings](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodySolverSettings?application_version=5.8) | Sets the body solver settings etc for a physics component body. |
| [Set Physics Body Source Bone](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodySourceBone?application_version=5.8) | Sets what bone is used as a source transform for the physics body. |
| [Set Physics Body Target Bone](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyTargetBone?application_version=5.8) | Sets what bone is targeted by the simulation - i.e. where the simulation output is written to. |
| [Set Physics Body Update Kinematic From Simulation](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsBodyUpdateKinematicFromSimulation?application_version=5.8) | If true, then kinematic objects will be written back from simulation to the bones. |
| [Set Physics Control Angular Damping Ratio](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlAngularDampingRatio?application_version=5.8) | Sets the Angular Damping Ratio of a Physics Control |
| [Set Physics Control Angular Strength](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlAngularStrength?application_version=5.8) | Sets the Angular Strength of a Physics Control |
| [Set Physics Control Custom Control Point](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlCustomControlPoint?application_version=5.8) | Sets the custom control point on a control |
| [Set Physics Control Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlData?application_version=5.8) | Sets the control data for a physics control |
| [Set Physics Control Data And Multiplier](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlDataAndMultiplier?application_version=5.8) | Sets the control data and multiplier for a physics control |
| [Set Physics Control Enabled](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlEnabled?application_version=5.8) | Sets whether a control is enabled |
| [Set Physics Control Linear Damping Ratio](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlLinearDampingRatio?application_version=5.8) | Sets the Linear Damping Ratio of a Physics Control |
| [Set Physics Control Linear Strength](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlLinearStrength?application_version=5.8) | Sets the Linear Strength of a Physics Control |
| [Set Physics Control Multiplier](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlMultiplier?application_version=5.8) | Sets the multipliers for a physics control |
| [Set Physics Control Target](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlTarget?application_version=5.8) | Sets the target for a physics control |
| [Set Physics Control Target Velocity Multipliers](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsControlTargetVelocityMultipliers?application_version=5.8) | Sets the Target velocity multipliers of a Physics Control |
| [Set Physics Joint Cone Constraint Limit](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointConeConstraintLimit?application_version=5.8) | Sets the joint cone limit |
| [Set Physics Joint Drive Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointDriveProperties?application_version=5.8) | Sets the joint drive for a physics component body |
| [Set Physics Joint Drive Use Skeletal Animation](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointDriveUseSkeletalAnimation?application_version=5.8) | Sets the joint drive for a physics component body |
| [Set Physics Joint Enabled](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointEnabled?application_version=5.8) | Specifies whether a Physics Joint should be enabled or not |
| [Set Physics Joint Linear Constraint Limit](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointLinearConstraintLimit?application_version=5.8) | Sets the joint linear limit |
| [Set Physics Joint Properties](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointProperties?application_version=5.8) | Sets the joint data for a physics joint component |
| [Set Physics Joint Twist Constraint Limit](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsJointTwistConstraintLimit?application_version=5.8) | Sets the joint twist limit |
| [Set Physics Solver Allow CCD](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsSolverAllowCCD?application_version=5.8) | Enables/disables support for CCD in the solver. |
| [Set Physics Solver External Velocity](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsSolverExternalVelocity?application_version=5.8) | Sets the external velocity of the simulation - used for adding wind effects. |
| [Set Physics Solver Space Motion](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsSolverSpaceMotion?application_version=5.8) | Sets the solver's simulation space motion settings (conditioning + nested inertial-force / drag). |
| [Set Physics Solver Teleport Detection](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetPhysicsSolverTeleportDetection?application_version=5.8) | Sets the solver's teleport-detection thresholds. |
| [Spawn Physics Body](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnPhysicsBody?application_version=5.8) | Adds a new physics body as a component on the owner element. |
| [Spawn Physics Components](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnPhysicsComponents?application_version=5.8) | Adds a set of physics components including the body, joint and controls. |
| [Spawn Physics Control](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnPhysicsControl?application_version=5.8) | Adds a new physics control as a component on the owner element. |
| [Spawn Physics Joint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnPhysicsJoint?application_version=5.8) | Adds a new Physics Joint as a component on the owner element. |
| [Spawn Physics Solver](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpawnPhysicsSolver?application_version=5.8) | Adds a new physics solver as a component on the owner element. |
| [Step Physics Solver](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/StepPhysicsSolver?application_version=5.8) | Steps the specified physics solver |
| [Update Physics Control Target](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/UpdatePhysicsControlTarget?application_version=5.8) | Sets the target for a physics control and updates the target velocities based on the previous targets (which will be overwritten) |

### Simulation

| Node | Description |
| --- | --- |
| [Chain Harmonics](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ChainHarmonics?application_version=5.8) | Given a root will drive all items underneath in a chain based harmonics spectrum |
| [Harmonics](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Harmonics?application_version=5.8) | Drives an array of items through a harmonics spectrum |

### Simulation|Accumulate

| Node | Description |
| --- | --- |
| [AccumulateAdd](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulateAdd?application_version=5.8) | Adds a value over time over and over again Adds a vector over time over and over again |
| [AccumulateLerp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulateLerp?application_version=5.8) | Interpolates two values over time over and over again Interpolates two vectors over time over and over again Interpolates two quaternions over time over and over again Interpolates two transforms over time over and over again |
| [AccumulateMul](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulateMul?application_version=5.8) | Multiplies a value over time over and over again Multiplies a vector over time over and over again |
| [AccumulateMul](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulateMul?application_version=5.8) | Multiplies a quaternion over time over and over again Multiplies a transform over time over and over again |
| [AccumulateRange](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulateRange?application_version=5.8) | Accumulates the min and max values over time |

### Simulation|Springs

| Node | Description |
| --- | --- |
| [Spring Interpolate](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpringInterpolate?application_version=5.8) | Uses a simple spring model to interpolate a quaternion from Current to Target. |
| [SpringInterp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SpringInterp?application_version=5.8) | Uses a simple spring model to interpolate a float from Current to Target. |
| [Verlet (Vector)](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/VerletVector?application_version=5.8) | Simulates a single position over time using Verlet integration. |

### Simulation|Time

| Node | Description |
| --- | --- |
| [Accumulated Time](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AccumulatedTime?application_version=5.8) | Simulates a time value - can act as a timeline playing back |
| [AlphaInterp](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/AlphaInterp?application_version=5.8) | Takes in a float value and outputs an accumulated value with a customized scale and clamp Takes in a vector value and outputs an accumulated value with a customized scale and clamp Takes in a quaternion value and outputs an accumulated value with a customized scale and clamp |
| [DeltaFromPrevious](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DeltaFromPrevious?application_version=5.8) | Computes the difference from the previous value going through the node |
| [KalmanFilter](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/KalmanFilter?application_version=5.8) | Averages a value over time. |
| [Time Loop](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TimeLoop?application_version=5.8) | Simulates a time value - and outputs loop information |
| [TimeOffset](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TimeOffset?application_version=5.8) | Records a value over time and can access the value from the past |
| [Timer Value](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TimerValue?application_version=5.8) | Starts a timer and provides access to the time simulation |

### Splines

| Node | Description |
| --- | --- |
| [Closest Parameter From Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ClosestParameterFromSpline?application_version=5.8) | Retrieves the closest U value from a given Spline and a position |
| [Draw Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/DrawSpline?application_version=5.8) | Draws the given spline in the viewport |
| [Fit Chain on Spline Curve](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FitChainonSplineCurve?application_version=5.8) | Fits a given chain to a spline curve. |
| [Fit Spline Curve on Chain](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FitSplineCurveonChain?application_version=5.8) | Fits a given spline curve to a chain. |
| [Get Length At Param Of Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetLengthAtParamOfSpline?application_version=5.8) | Retrieves the length from a given Spline |
| [Get Length Of Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetLengthOfSpline?application_version=5.8) | Retrieves the length from a given Spline |
| [Parameter At Length Percentage](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ParameterAtLengthPercentage?application_version=5.8) | Returns the U parameter of a spline given a length percentage (0.0 - 1.0) |
| [Position From Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/PositionFromSpline?application_version=5.8) | Retrieves the position from a given Spline and U value |
| [Set Spline Points](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetSplinePoints?application_version=5.8) | Set the points of a spline, given a spline and an array of positions |
| [Set Spline Transforms](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetSplineTransforms?application_version=5.8) | Set the points of a spline, given a spline and an array of transforms |
| [Spline Constraint](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SplineConstraint?application_version=5.8) | Fits a given chain to a spline curve. |
| [Spline From Points](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SplineFromPoints?application_version=5.8) | Creates a Spline curve from an array of positions |
| [Spline From Transforms](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SplineFromTransforms?application_version=5.8) | Creates a Spline curve from an array of transforms |
| [Tangent From Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TangentFromSpline?application_version=5.8) | Retrieves the tangent from a given Spline and U value |
| [Transform From Spline](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformFromSpline?application_version=5.8) | Retrieves the transform from a given Spline and U value based on the given primary and secondary axis |
| [Transform From Spline (with UpVector)](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/TransformFromSplinewithUpVector?application_version=5.8) | Retrieves the transform from a given Spline and U value based on the given Up Vector and Roll |

### Tests

| Node | Description |
| --- | --- |
| [Interpolate Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/InterpolateArray?application_version=5.8) | Interpolates along an array of transforms, treating them as sequential control points. |

### Transforms

| Node | Description |
| --- | --- |
| [Copy Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/CopyTransform?application_version=5.8) | Copies the transform (or selected components) from one hierarchy element to another. |
| [Get Relative Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetRelativeTransform?application_version=5.8) | GetRelativeTransform is used to retrieve a single transform from a hierarchy in the space of another transform |
| [Get Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetTransform?application_version=5.8) | GetTransform is used to retrieve a single transform from a hierarchy. |
| [Get Transform Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetTransformArray?application_version=5.8) | GetTransformArray is used to retrieve an array of transforms from the hierarchy. |
| [Modify Transforms](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ModifyTransforms?application_version=5.8) | Modify Transforms is used to perform a change in the hierarchy by setting one or more bones' transforms |
| [Offset Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/OffsetTransform?application_version=5.8) | Offset Transform is used to add an offset to an existing transform in the hierarchy. |
| [Set Relative Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetRelativeTransform?application_version=5.8) | SetRelativeTransform is used to set a single transform from a hierarchy in the space of another item SetRelativeTranslation is used to set a single translation from a hierarchy in the space of another item SetRelativeRotation is used to set a single rotation from a hierarchy in the space of another item |
| [Set Scale](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetScale?application_version=5.8) | SetScale is used to set a single scale on hierarchy. |
| [Set Transform](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetTransform?application_version=5.8) | SetTransform is used to set a single transform on hierarchy. |
| [Set Transform Array](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetTransformArray?application_version=5.8) | SetTransformArray is used to set an array of transforms on the hierarchy. |

### Uncategorized

| Node | Description |
| --- | --- |
| [Cast](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Cast?application_version=5.8) | Turns the given bool into a float value Turns the given bool into an integer value Makes a color from a single float Makes a color from a single double Returns the double cast to an int (this uses floor) Returns the double cast to a float Returns the float cast to an int (this uses floor) Returns the float cast to a double Returns the int cast to a float Returns the int cast to a double Makes a transform from a matrix Makes a matrix from a transform Makes a quaternion from a rotator Retrieves the rotator Makes a quaternion based transform from a euler based transform Retrieves a euler based transform from a quaternion based transform Makes a vector from a single float Makes a vector from a single double Casts the provided item key to its name |
| [From String](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/FromString?application_version=5.8) | Converts a string into any value |
| [Get User Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/GetUserData?application_version=5.8) | Retrieves a value from a namespaced user data |
| [Print](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/Print?application_version=5.8) | Prints any value to the log |
| [Set Shape Library from User Data](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/SetShapeLibraryfromUserData?application_version=5.8) | Allows to set / add a shape library on the running control rig from user data |
| [Shape Exists](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ShapeExists?application_version=5.8) | Checks whether or not a shape is available in the rig's shape libraries |
| [To String](https://dev.epicgames.com/documentation/unreal-engine/node-reference/ControlRig/ToString?application_version=5.8) | Converts any value to string |
