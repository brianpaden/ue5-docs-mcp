# Android Multi-View

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/android-multiview-in-unreal-engine

> Application Version: 5.8

Setup guide for Android Multi-View

## Setup Android for Unreal Engine

To successfully package ASIS (Android Single Instance Service), you will need to setup Android SDK and NDK. Unreal Engine (UE) uses Android Studio and the Android SDK Command-Line Tools to download and install the Android SDK components required to develop Android projects. Follow the following documentation:

- [Setting Up Android SDK and NDK](https://dev.epicgames.com/documentation/unreal-engine/set-up-android-sdk-ndk-and-android-studio-using-turnkey-for-unreal-engine?application_version=5.5) — Install Android Studio and automatically add SDK components.

If you are using Unreal Engine 5.5.x, enable the following SDK Platforms and Tools:

![enable sdk platform and tools options](https://dev.epicgames.com/community/api/documentation/image/9f803c9d-c2af-4bf3-bd17-b5c06c5a065d)

![enable settings](https://dev.epicgames.com/community/api/documentation/image/23154aa5-8bfe-4d09-b2a6-d3ec4ab22332)

![enable settings](https://dev.epicgames.com/community/api/documentation/image/b33450e9-47d0-466d-968b-cc11c7e5f18a)

## Create project from template

With Android SDK/NDK installed, we can now setup the ASIS template plugin. The plugin is delivered as a separate archive, so manual steps need to be done to prepare UE source code.

## Get UE5.\* source code

Pull the latest source code from UE5 Main (Perforce or Github)

Perforce:

- [Accessing Unreal Engine with Perforce](accessing-unreal-engine-with-perforce.md)

Github:

- [Downloading Unreal Engine Source Code from GitHub](downloading-source-code-in-unreal-engine.md)

## Setup ASIS Plugin

### If using Perforce:

1. Navigate to ASIS plugin folder: `UE5_Main\Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService`
2. Inside the `AndroidSingleInstanceService` folder, open the `Templates` folder: `UE5_Main/Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService\Templates\`

### If using Github:

Unzip Archive provided by Epic and copy ASIS plugin contents to: `Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService`

### Copy the Template

![Image](https://dev.epicgames.com/community/api/documentation/image/5db5d19f-edc5-4a62-b209-7cb76cf8b2f5)

Copy the **TP\_HMI\_ASIS** folder to the **UE5/Templates/**

![Image](https://dev.epicgames.com/community/api/documentation/image/238795c4-62b4-4d70-95b1-460c039166a3)

Next copy the following code to the **UE5\_Main/Templates/TemplateCategories.ini**

```cpp
Categories=(Key="HMI", LocalizedDisplayNames=((Language="en",Text="Automotive\nHMI &\nVehicle Cockpit using Android Single Instance Service")), LocalizedDescriptions=((Language="en",Text="Find templates for automotive vehicle cockpit using Android Single Instance Service"), Icon="TP_HMI_ASIS/Media/AutomotiveHMI_2x.png", IsMajorCategory=true)
```

Run UnrealEditor. Now we should see the new HMI template when we open the Unreal Engine Project browser:

## Create Project from HMI template

![Image](https://dev.epicgames.com/community/api/documentation/image/bf2de8d6-68b7-48ed-82af-4d63c6aace57)

The project should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/086c84d1-2657-4da7-a49b-a51fbad0f358)

![Image](https://dev.epicgames.com/community/api/documentation/image/671e10f5-8206-4f1d-be7b-852d9d897f3e)

## Add ASIS plugin to existing Project

If you have an existing project you need to add ASIS to, do the following:

1. Enable ASIS in the Plugin Settings ![Image](https://dev.epicgames.com/community/api/documentation/image/3301ce4e-af29-4578-b0c4-3d5e523c26c9)
2. Add remap plugin directory. Add next code to the {ProjectName}/Config/DefaultGame.ini ```cpp [Staging] +RemapDirectories=(From="Engine/Restricted/NotForLicensees/Plugins/AndroidSingleInstanceService", To="Engine/Plugins/Runtime/AndroidSingleInstanceService") +RemapDirectories=(From="Engine/Restricted/NotForLicensees/Plugins/Experimental/MultiWindow", To="Engine/Plugins/Experimental/MultiWindow") ```
3. Open your project and enable the following ASIS plugin settings ![Image](https://dev.epicgames.com/community/api/documentation/image/2948c77f-9203-4963-88cb-9ae2f7a212b7)

### Package and run ASIS example

With Android SDK/NDK and the Template setup in Unreal Engine, we can now package the project as Android application:

![Image](https://dev.epicgames.com/community/api/documentation/image/0d503357-e2c1-4ef3-aaa9-0806c80e793f)

![Image](https://dev.epicgames.com/community/api/documentation/image/5ffac063-bc87-448f-949d-a7ebadf7a63f)

## App Communication

With the app packaged from Unreal Engine, we will use an example client app to communicate with the Unreal Engine APK

The Unreal Engine Package will have 3 artifacts.

1. APK with Android Service. It is located in the folder that was chosen while project package dialog.
2. ASIS helper libraries that are used in the client applications. ```cpp Binaries/Android/aars ├── asisclientlib-1.0.1-debug.aar ├── asisclientlib-1.0.1-debug.jar ├── asiscommon-1.0.1-debug.aar ```
3. Example of client application that communicates with Service. This is NOT located in the packaged project instead in the Binaries folder of your Unreal Engine Project. The location is **\Unreal Projects\\*Project\_Name\*\Binaries\Android** ![Image](https://dev.epicgames.com/community/api/documentation/image/a766cf45-2e03-4b6c-a5ef-972f0039091f)

You can use Android Studio to open the Android project. It will automatically go through the android build process once you open it.

![Image](https://dev.epicgames.com/community/api/documentation/image/2e4a8cf4-9804-4bee-8ee1-7ab41177314a)

Or you could use command line.

cmd could be using to generate client apk

```cpp
cd {Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\
gradlew assembleDebug
```

The apk will be generated in: 
`{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\app\build\outputs\apk\debug\app-debug.apk`

Back in Android Studio and with an Android device selected, you can run the app with **Shift**+**F10** or select the green Play button at the top menu

![Image](https://dev.epicgames.com/community/api/documentation/image/f9fa29fb-d29d-49c3-b1ea-6231ee4bf30c)

### After installation Service

Now run install the Unreal Engine apk run applications to your device. You can use cmd line in the Unreal Engine package folder and run adb

![Image](https://dev.epicgames.com/community/api/documentation/image/8ec2ae00-f4d2-44f9-8137-4f17476cc54a)

In the Android App, select Activate View1, View2, and View3 to view the Android Service communicating with the Unreal Engine application

![Image](https://dev.epicgames.com/community/api/documentation/image/d9bc1f18-69ea-488f-982c-5e53b01c5d88)

### Enable Multiview

Multiview works from version UE 5.6. Enabling Multiview requires AndroidSingleInstanceService Plugin. Go through the previous steps to enable ASIS then you can start here.

**Enable** the **Multiview** plugin in the plugin settings.

![Image](https://dev.epicgames.com/community/api/documentation/image/3457f52d-c485-4cab-a564-b88b2ef2f552)

Create two cameras in the level to test Multiview. The TP\_HMI\_Automotive will be used for this example.

![Image](https://dev.epicgames.com/community/api/documentation/image/60e3ad08-020f-4418-84a7-5b5e98048168)

Next, open the Level Blueprint. Add the Camera Actors to the Blueprints. Drag off the Camera Actor node and Select ‘Get Camera View’. Then Delete the Get Camera Node, we just need the Camera Component Object Reference.

![Image](https://dev.epicgames.com/community/api/documentation/image/0c2210db-7d46-4cbf-9d40-9141a8beec97)

Then create `Register Camera for Asis`. Connect the camera object node to the respective nodes. Make sure to set the Camera Id to 1 and 2 for each camera. Connect the execution pins to **Event Begin Play.**

![Image](https://dev.epicgames.com/community/api/documentation/image/fba0264f-dcf9-48c7-bbd7-93fcb20d65b6)

Package the project for Android.

![Image](https://dev.epicgames.com/community/api/documentation/image/72ef523c-621e-466b-a4b6-243ca535a7b7)

Now we will open the client app in Android Studio. Open the example client Android application project. This is NOT located in the packaged project instead in the Binaries folder of your Unreal Engine Project. The location for the course code for client app is: 
`{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\`

Next, switch from standard ASIS to MultiviewEdit.

Edit `Binaries\Android\ExampleUseCase_{Project_Name}\app\src\main\AndroidManifest.xml`Change game activity to **ActivityForMultiView** line 22.

![Image](https://dev.epicgames.com/community/api/documentation/image/828baec2-68a7-4629-85b9-0eab60cb35db)

In Android Studio and with an Android device connected, you can run the app with Shift+F10 or select the green Play button at the top menu.

After installation Service

Now run install the Unreal Engine apk run applications to your device. You can use cmd line in the Unreal Engine package folder and run adb.

![Image](https://dev.epicgames.com/community/api/documentation/image/af489775-c77c-4d79-ab99-c351ea8c80f9)

Select the Attach/Detach View1 and Attach/Detach View2 to view the cameras. You now have ASIS with multiview working on Android.

### Architecture Overview

![Image](https://dev.epicgames.com/community/api/documentation/image/1bc11aff-bb73-4d76-bd8e-12b0c943cade)

Supported approaches

![Image](https://dev.epicgames.com/community/api/documentation/image/a3fa4f76-cf66-485c-be67-4e3a76d45944)

![Image](https://dev.epicgames.com/community/api/documentation/image/62b48736-8493-47f9-9c3d-1b53205e2f75)

![Image](https://dev.epicgames.com/community/api/documentation/image/0fa5d621-b9b0-4719-a078-02c153bca320)

### Interface Description

Class `ASISConnection`

This class allows establishing a connection and communicating with an ASIS service. It encapsulates the complexities of this communication and provides an easy to use interface for sending and receiving data and commands.

`ASISConnection.ASISConnectionCallBacks` interface defines callbacks for ASISConnection events. Implement this interface when you want to handle connection success events.

```java
public interface ASISConnectionCallBacks
{
void onConnectionSuccess();
void onServiceDisconnected();
}
```

`onConnectionSuccess()` - is called when connection to the service was successfully established.

`onServiceDisconnected()` -  is  called when a connection to the Service has been lost

`ASISConnection.EngineMessagesListener` interface defines a listener for engine messages.  Implement this interface when you want to handle messages from the engine.

```java
public interface EngineMessagesListener
{
void onEngineMessage(Message message);
}
```

`onEngineMessage(Message message)` - called when a message is received from the engine.

`Message` - values of the incoming message

Class `ASISConnection.ConnectionBuilder`

This class implements the builder design pattern to create instances of `ASISConnection`. It follows a fluent style where methods can be chained, allowing for more readability when multiple parameters are required.

```java
ConnectionBuilder(Context ctx)
```

Initializes a new instance of the `ConnectionBuilder` class using the given Context.

Parameters

- `ctx` - The Context in which to create the ConnectionBuilder.

```java
public ConnectionBuilder withConnectionListener(ASISConnectionCallBacks connectionListener)
```

Sets the ASISConnectionCallBacks listener for the ASISConnection.

Parameters

- `connectionListener` - The ASISConnectionCallBacks listener to set.

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withEngineMessageListener(EngineMessagesListener engineMessageListener)
```

Sets the EngineMessagesListener for the ASISConnection.

Parameters

- `engineMessageListener` - The EngineMessagesListener listener to set.

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withConnectionId(String connectionID)
```

Sets the connectionID for the ASISConnection.

Parameters

- `connectionID` - string with connectioID

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withServicePackageName(String packageName)
```

Override default service package name

Parameters

- `packageName` - service package name (com.epicgames.PROJECTNAME)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withServiceClassName(String className)
```

Override default service class name

Parameters

1. `className` - service class name (com.epicgames.makeaar.UnrealSharedInstanceService)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withObbModuleName(String obbModuleName)
```

Override default obbModuleName

Parameters

- obbModuleName - content obb name (UE project name)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```cpp
public ConnectionBuilder withInsightsTracing()
```

Enable InsightsTracing

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withCommandLineArgs(String cmdArgs)
```

Override default command line args

Parameters

1. cmdArgs - command line arguments to start UE

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ConnectionBuilder withOverridePropagateAlpha(boolean value)
```

Override default mobile propagate alpha value

Parameters

- `value` - override mobile propagate alpha value

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```java
public ASISConnection build()
```

Builds an ASISConnection instance using the parameters that have been set.

Returns

- A new ASISConnection instance.

Example:

```java
public class UseServiceActivity extends Activity
     implements ASISConnection.ASISConnectionCallBacks,
   ASISConnection.EngineMessagesListener
....
ASISConnection mServiceConnection ;
...

mServiceConnection = new ASISConnection.ConnectionBuilder(this)					.withServicePackageName("com.epicgames.UE_PROJECT")
		.withObbModuleName("UE_PROJECT")
		.withConnectionListener(this)
```

<!-- truncated: 10 of 14 lines --> — see [source](android-multiview-in-unreal-engine.md)

```java
ASISConnection(ConnectionBuilder builder)
```

Constructor that takes a `ConnectionBuilder` as an argument.ConnectionBuilder

This constructor is typically used through the `ConnectionBuilder`'s `build()` method.

```java
public boolean bindToUnrealInstanceService()
```

Binds  to an android single instance service by the given caller.

Returns

- `true` if binding was successful, false otherwise.

```java
public void unbindToUnrealInstanceService()
```

Unbinds from the Unreal Engine instance service.

```java
public boolean isBoundToService()
```

Checks whether the application is currently bound to the service.

Returns

- This method returns true if the application is bound to the service.

```java
public int attachSurfaceToService(int displayIndex, Surface externalSurface)
```

Attach an external surface to the service for rendering.

Parameters:

- displayIndex: the index of the display, 0 for single display.
- externalSurface: the Surface to attach.

Returns:

- the ID of the attached Surface.

```java
public boolean detachSurfaceFromService(int attachId, Handler.Callback callback)
```

Detaches a Surface from the service by attaching ID.

Parameters:

- attachId: the ID of the attachment to detach the Surface.
- callback: a callback that will be called when detachment is complete.

Returns

- true if detachment was initiated successfully, false otherwise.

```java
public boolean sendData(String key, Object value)
```

This method allows you to send key-value data to the ASIS Service.

Parameters

- key: A String that represents the key for the data being sent.
- value: The piece of data to be sent.

Returns

- This method returns a boolean that indicates whether the data was sent successfully.

```java
public boolean consoleCommand(String consoleCommand)
```

Sends a console command to the connected service.

Parameters

- consoleCommand: A String with a console command.

Returns

- Returns true if the message was sent successfully.

```java
public boolean sendTouchEvent(MotionEvent event, int attachId)
```

Forward touch event to the service from attached surfaces.

Parameters

- event: Android MotionEvent representing the touch event.
- attachId the ID associated with the surface.

Returns

- Returns true if the touch event was sent successfully, false otherwise.

### Android application integration

Import ASIS java libraries to your project.

- Copy generated libraries from {Project\_Name}\Binaries\Android\aars to your app space (e.g libs)

```cpp
{Android_app}/libs
├── asisclientlib-1.0.1-debug.aar
├── asisclientlib-1.0.1-debug.jar
├── asiscommon-1.0.1-debug.aar
└── asiscommon-1.0.1-debug.jar
```

- Add import to the lig via build.gradle

```java
android {
 	...
	repositories {
		flatDir { dirs 'libs' }
	}
...
}

def asiscommonVersion = "1.0.1"
def asisclientlibVersion = "1.0.1"
```

<!-- truncated: 10 of 16 lines --> — see [source](android-multiview-in-unreal-engine.md)

The application activity lifecycle sequence diagram:

![Image](https://dev.epicgames.com/community/api/documentation/image/addcb1c9-88a1-474d-92a0-0013db0b4d79)
