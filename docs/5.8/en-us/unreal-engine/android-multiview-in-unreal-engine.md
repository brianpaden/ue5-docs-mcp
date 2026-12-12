# Android Multi-View

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/android-multiview-in-unreal-engine

> Application Version: 5.8

## Setup Android for Unreal Engine

To successfully package ASIS (Android Single Instance Service), you will need to setup Android SDK and NDK. Unreal Engine (UE) uses Android Studio and the Android SDK Command-Line Tools to download and install the Android SDK components required to develop Android projects. Follow the following documentation:

- Related Document

If you are using Unreal Engine 5.5.x, enable the following SDK Platforms and Tools:

![enable sdk platform and tools options](https://dev.epicgames.com/community/api/documentation/image/2f39b8c7-5588-4c5c-9017-afb013123893)

![enable settings](https://dev.epicgames.com/community/api/documentation/image/b981e3a3-6f3c-4eb0-bbc1-33b8146209b7)

![enable settings](https://dev.epicgames.com/community/api/documentation/image/7ccc6db8-936f-4777-93ab-4bd8a5712b5b)

## Create project from template

With Android SDK/NDK installed, we can now setup the ASIS template plugin. The plugin is delivered as a separate archive, so manual steps need to be done to prepare UE source code.

## Get UE5.\* source code

Pull the latest source code from UE5 Main (Perforce or Github)

Perforce:

- [Accessing Unreal Engine with Perforce](https://dev.epicgames.com/documentation/unreal-engine/accessing-unreal-engine-with-perforce?application_version=5.8)

Github:

- [Downloading Unreal Engine Source Code from GitHub](https://dev.epicgames.com/documentation/unreal-engine/downloading-source-code-in-unreal-engine?application_version=5.8)

## Setup ASIS Plugin

### If using Perforce:

1. Navigate to ASIS plugin folder: `UE5_Main\Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService`
2. Inside the `AndroidSingleInstanceService` folder, open the `Templates` folder: `UE5_Main/Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService\Templates\`

### If using Github:

Unzip Archive provided by Epic and copy ASIS plugin contents to: `Engine\Restricted\NotForLicensees\Plugins\AndroidSingleInstanceService`

### Copy the Template

![Image](https://dev.epicgames.com/community/api/documentation/image/42c4d3d5-490b-47b3-b9dc-d6ce62cadae0)

Copy the **TP\_HMI\_ASIS** folder to the **UE5/Templates/**

![Image](https://dev.epicgames.com/community/api/documentation/image/785abef4-bc99-44d5-b8e8-6500cf5ddac5)

Next copy the following code to the **UE5\_Main/Templates/TemplateCategories.ini**

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "Categories=(Key=&quot;HMI&quot;, LocalizedDisplayNames=((Language=&quot;en&quot;,Text=&quot;Automotive\\nHMI &amp;\\nVehicle Cockpit using Android Single Instance Service&quot;)), LocalizedDescriptions=((Language=&quot;en&quot;,Text=&quot;Find templates for automotive vehicle cockpit using Android Single Instance Service&quot;), Icon=&quot;TP_HMI_ASIS/Media/AutomotiveHMI_2x.png&quot;, IsMajorCategory=true)",
  "lines_of_code": 1,
  "id": 44612,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--252ac85cda1f3e2ee3673088af6524404eaeade4d757efb0bfe9ad220d4eca31",
  "settings": {
    "is_hidden": false
  }
}
```

Run UnrealEditor. Now we should see the new HMI template when we open the Unreal Engine Project browser:

## Create Project from HMI template

![Image](https://dev.epicgames.com/community/api/documentation/image/7f007f67-dee2-4b17-9744-a94447a6665d)

The project should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/956f735b-a004-4f8b-bb4f-b43ec911d4af)

![Image](https://dev.epicgames.com/community/api/documentation/image/3105d159-ae51-4af1-86e8-99262f27309c)

## Add ASIS plugin to existing Project

If you have an existing project you need to add ASIS to, do the following:

1. Enable ASIS in the Plugin Settings ![Image](https://dev.epicgames.com/community/api/documentation/image/efb11471-2d9e-4bf8-8774-3aa626240a88)
2. Add remap plugin directory. Add next code to the {ProjectName}/Config/DefaultGame.ini
3. Open your project and enable the following ASIS plugin settings ![Image](https://dev.epicgames.com/community/api/documentation/image/f1faaf57-7249-4d3b-95bf-c512b4acf4e4)

### Package and run ASIS example

With Android SDK/NDK and the Template setup in Unreal engine, we can now package the project as Android application:

![Image](https://dev.epicgames.com/community/api/documentation/image/b8417101-24a3-4a3f-8b44-1c02ce38e5b4)

![Image](https://dev.epicgames.com/community/api/documentation/image/197a38bd-42c9-4ecc-ad41-57b6c90189b0)

## App Communication

With the app packaged from Unreal Engine, we will use an example client app to communicate with the Unreal Engine APK

The Unreal Engine Package will have 3 artifacts.

1. APK with Android Service. It is located in the folder that was chosen while project package dialog.
2. ASIS helper libraries that are used in the client applications.
3. Example of client application that communicates with Service. This is NOT located in the packaged unreal project instead in the Binaries folder of your Unreal Engine Project. The location is **\Unreal Projects\\*Project\_Name\*\Binaries\Android** ![Image](https://dev.epicgames.com/community/api/documentation/image/fdd46573-36d0-444c-8648-057563f5d357)

You can use Android Studio to open the Android project. It will automatically go through the android build process once you open it.

![Image](https://dev.epicgames.com/community/api/documentation/image/e3a989fd-8603-4985-9c94-25c6e1f2bbc3)

Or you could use command line.

cmd could be using to generate client apk

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "cd {Project_Name}\\Binaries\\Android\\ExampleUseCase_{Project_Name}\\\ngradlew assembleDebug",
  "lines_of_code": 2,
  "id": 44615,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--548a20a00cb40af0e2d9b843303fa6f558c289b1637afa0930105fbb4c4cf2a6",
  "settings": {
    "is_hidden": false
  }
}
```

The apk will be generated in: 
`{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\app\build\outputs\apk\debug\app-debug.apk`

Back in Android Studio and with an Android device selected, you can run the app with **Shift**+**F10** or select the green Play button at the top menu

![Image](https://dev.epicgames.com/community/api/documentation/image/79545ae6-3b23-4513-bc32-6737775e2b0e)

### After installation Service

Now run install the Unreal Engine apk run applications to your device. You can use cmd line in the Unreal Engine package folder and run adb

![Image](https://dev.epicgames.com/community/api/documentation/image/f913e998-294d-4d87-80f6-c7f999e09e45)

In the Android App, select Activate View1, View2, and View3 to view the Android Service communicating with the Unreal Engine application

![Image](https://dev.epicgames.com/community/api/documentation/image/33d32a01-c7a8-4153-976c-6d34398870f7)

### Enable Multiview

Multiview works from version UE 5.6. Enabling Multiview requires AndroidSingleInstanceService Plugin. Go through the previous steps to enable ASIS then you can start here.

**Enable** the **Multiview** plugin in the plugin settings.

![Image](https://dev.epicgames.com/community/api/documentation/image/1ca55dc5-01ad-489a-95dd-ba1819964c20)

Create two cameras in the level to test Multiview. The TP\_HMI\_Automotive will be used for this example.

![Image](https://dev.epicgames.com/community/api/documentation/image/407226f9-1ad9-41ea-a5f0-d4ef811f73eb)

Next, open the Level Blueprint. Add the Camera Actors to the Blueprints. Drag off the Camera Actor node and Select ‘Get Camera View’. Then Delete the Get Camera Node, we just need the Camera Component Object Reference.

![Image](https://dev.epicgames.com/community/api/documentation/image/ed0d96f2-f07a-408e-aad7-5c5a974f9d0f)

Then create `Register Camera for Asis`. Connect the camera object node to the respective nodes. Make sure to set the Camera Id to 1 and 2 for each camera. Connect the execution pins to **Event Begin Play.**

![Image](https://dev.epicgames.com/community/api/documentation/image/abf33a0d-920a-475c-9729-0d2696d05ec3)

Package the project for Android.

![Image](https://dev.epicgames.com/community/api/documentation/image/de1a802d-8e85-42d1-a7d2-824c9ec9ead1)

Now we will open the client app in Android Studio. Open the example client Android application project. This is NOT located in the packaged unreal project instead in the Binaries folder of your Unreal Engine Project. The location for the course code for client app is: 
`{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\`

Next, switch from standard ASIS to MultiviewEdit.

Edit `Binaries\Android\ExampleUseCase_{Project_Name}\app\src\main\AndroidManifest.xml`Change game activity to **ActivityForMultiView** line 22.

![Image](https://dev.epicgames.com/community/api/documentation/image/4c21eeaa-f57a-4966-9c5e-b983be3f97cc)

In Android Studio and with an Android device connected, you can run the app with Shift+F10 or select the green Play button at the top menu.

After installation Service

Now run install the Unreal Engine apk run applications to your device. You can use cmd line in the Unreal Engine package folder and run adb.

![Image](https://dev.epicgames.com/community/api/documentation/image/bee98ed0-0314-4c82-9a67-92833c7c32ff)

Select the Attach/Detach View1 and Attach/Detach View2 to view the cameras. You now have ASIS with multiview working on Android.

### Architecture Overview

![Image](https://dev.epicgames.com/community/api/documentation/image/9bdb2ffd-42b9-4d35-8b3c-7cc4328c07e5)

Supported approaches

![Image](https://dev.epicgames.com/community/api/documentation/image/1b968204-79ae-49ae-bbfd-b44f64f5b463)

![Image](https://dev.epicgames.com/community/api/documentation/image/a8c27224-b1c2-45a6-946e-2c1244e647fe)

![Image](https://dev.epicgames.com/community/api/documentation/image/dfa55647-ba45-484f-97a0-2a02d0ba014c)

### Interface Description

Class `ASISConnection`

This class allows establishing a connection and communicating with an ASIS service. It encapsulates the complexities of this communication and provides an easy to use interface for sending and receiving data and commands.

`ASISConnection.ASISConnectionCallBacks` interface defines callbacks for ASISConnection events. Implement this interface when you want to handle connection success events.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public interface ASISConnectionCallBacks\n{\nvoid onConnectionSuccess();\nvoid onServiceDisconnected();\n}\n",
  "lines_of_code": 5,
  "id": 44616,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--e1a3903cc00e045f47fafa39e460fd33d056cb39ad0e88f309935da936e83701",
  "settings": {
    "is_hidden": false
  }
}
```

`onConnectionSuccess()` - is called when connection to the service was successfully established.

`onServiceDisconnected()` -  is  called when a connection to the Service has been lost

`ASISConnection.EngineMessagesListener` interface defines a listener for engine messages.  Implement this interface when you want to handle messages from the engine.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public interface EngineMessagesListener\n{\nvoid onEngineMessage(Message message);\n}\n",
  "lines_of_code": 4,
  "id": 44617,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--26f4a05b3d7a61d9ee00ab45cfbe12aca15d066568457eeaeea046ab3ca08dd1",
  "settings": {
    "is_hidden": false
  }
}
```

`onEngineMessage(Message message)` - called when a message is received from the engine.

`Message` - values of the incoming message

Class `ASISConnection.ConnectionBuilder`

This class implements the builder design pattern to create instances of `ASISConnection`. It follows a fluent style where methods can be chained, allowing for more readability when multiple parameters are required.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "ConnectionBuilder(Context ctx)",
  "lines_of_code": 1,
  "id": 44618,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--630a3916622f1cacfe7e205c6a42547b34ff05dcae7b7f5918408fb5accec163",
  "settings": {
    "is_hidden": false
  }
}
```

Initializes a new instance of the `ConnectionBuilder` class using the given Context.

Parameters

- `ctx` - The Context in which to create the ConnectionBuilder.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withConnectionListener(ASISConnectionCallBacks connectionListener)",
  "lines_of_code": 1,
  "id": 44619,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYxOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--5550ec4988f2df40ae1890917955572f8e557a5acdc1e16baf25b9c316dd9365",
  "settings": {
    "is_hidden": false
  }
}
```

Sets the ASISConnectionCallBacks listener for the ASISConnection.

Parameters

- `connectionListener` - The ASISConnectionCallBacks listener to set.

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withEngineMessageListener(EngineMessagesListener engineMessageListener)",
  "lines_of_code": 1,
  "id": 44620,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--6fe1f453276dd28c532d2e8b37ebc1e19ae753e446fe3bf30b67217cec9801cc",
  "settings": {
    "is_hidden": false
  }
}
```

Sets the EngineMessagesListener for the ASISConnection.

Parameters

- `engineMessageListener` - The EngineMessagesListener listener to set.

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withConnectionId(String connectionID)",
  "lines_of_code": 1,
  "id": 44621,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--d3d0625b7c33f7dc05ea55238ed1f829654fac1600abbf905b1269063cf6e8ad",
  "settings": {
    "is_hidden": false
  }
}
```

Sets the connectionID for the ASISConnection.

Parameters

- `connectionID` - string with connectioID

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withServicePackageName(String packageName)",
  "lines_of_code": 1,
  "id": 44622,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--9154f45903c1e17e84556ad571699fe060dde5a4a897b7c9965ec0326d2dbbb7",
  "settings": {
    "is_hidden": false
  }
}
```

Override default service package name

Parameters

- `packageName` - service package name (com.epicgames.PROJECTNAME)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withServiceClassName(String className)",
  "lines_of_code": 1,
  "id": 44623,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--92860ab1b09169a720a32fea6723bc285a38d8f0e2cffa2f2557fc4e1c230c6c",
  "settings": {
    "is_hidden": false
  }
}
```

Override default service class name

Parameters

1. `className` - service class name (com.epicgames.makeaar.UnrealSharedInstanceService)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withObbModuleName(String obbModuleName)",
  "lines_of_code": 1,
  "id": 44624,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--e33026d6994e3c612b19b7957c073286fc350f33d268e28a2b5826e2d57d9917",
  "settings": {
    "is_hidden": false
  }
}
```

Override default obbModuleName

Parameters

- obbModuleName - content obb name (UE project name)

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "public ConnectionBuilder withInsightsTracing()",
  "lines_of_code": 1,
  "id": 44625,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--a992f6e75990606d3c207bb72b7b55e02c8d5eb7efc708ea4fc360dd36f0ab95",
  "settings": {
    "is_hidden": false
  }
}
```

Enable InsightsTracing

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withCommandLineArgs(String cmdArgs)",
  "lines_of_code": 1,
  "id": 44626,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--d0c78437da6c6e48a0dcbd72b0021364457a57ec3040d4ce1f2ee42b1d14ef9b",
  "settings": {
    "is_hidden": false
  }
}
```

Override default command line args

Parameters

1. cmdArgs - command line arguments to start UE

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ConnectionBuilder withOverridePropagateAlpha(boolean value)",
  "lines_of_code": 1,
  "id": 44627,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--d410344b7721f62ece552111d5877df13d816008cf653dd4740b4bfaf7100728",
  "settings": {
    "is_hidden": false
  }
}
```

Override default mobile propagate alpha value

Parameters

- `value` - override mobile propagate alpha value

Returns

- The ConnectionBuilder instance, allowing for method chaining.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public ASISConnection build()",
  "lines_of_code": 1,
  "id": 44628,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--20e3b3ade87a90535cc918f3988e2dee2496e58975636bf293cc0989110a7fb4",
  "settings": {
    "is_hidden": false
  }
}
```

Builds an ASISConnection instance using the parameters that have been set.

Returns

- A new ASISConnection instance.

Example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public class UseServiceActivity extends Activity\n     implements ASISConnection.ASISConnectionCallBacks,\n   ASISConnection.EngineMessagesListener\n....\nASISConnection mServiceConnection ;\n...\n\nmServiceConnection = new ASISConnection.ConnectionBuilder(this)\t\t\t\t\t.withServicePackageName(&quot;com.epicgames.UE_PROJECT&quot;)\n\t\t.withObbModuleName(&quot;UE_PROJECT&quot;)\n\t\t.withConnectionListener(this)\n",
  "lines_of_code": 14,
  "id": 44629,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYyOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--21f4c53e8328a3d1dbd6a3dc2eff24c5e6470da5b2c0a179e72a9b674ecedadc",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "ASISConnection(ConnectionBuilder builder)",
  "lines_of_code": 1,
  "id": 44630,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--0bc9476651232b9c762051b253fbd74c4a1c0f584301f26ef745cd10ca7883a7",
  "settings": {
    "is_hidden": false
  }
}
```

Constructor that takes a `ConnectionBuilder` as an argument.ConnectionBuilder

This constructor is typically used through the `ConnectionBuilder`'s `build()` method.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean bindToUnrealInstanceService()",
  "lines_of_code": 1,
  "id": 44631,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--7f008f326897949d707d52432521ab69f30d0f06f601ae9714201c54d9b03ee1",
  "settings": {
    "is_hidden": false
  }
}
```

Binds  to an unreal android single instance service by the given caller.

Returns

- `true` if binding was successful, false otherwise.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public void unbindToUnrealInstanceService()",
  "lines_of_code": 1,
  "id": 44632,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--ea3560aa58b4f2b87d05bc79dcdc441075f633382b51d15e0672676db3aa3b08",
  "settings": {
    "is_hidden": false
  }
}
```

Unbinds from the Unreal instance service.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean isBoundToService()",
  "lines_of_code": 1,
  "id": 44633,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--a959ed4ff4abd71310117b09deddb38036cd9c2d0f42253361540345fc106133",
  "settings": {
    "is_hidden": false
  }
}
```

Checks whether the application is currently bound to the service.

Returns

- This method returns true if the application is bound to the service.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public int attachSurfaceToService(int displayIndex, Surface externalSurface)",
  "lines_of_code": 1,
  "id": 44634,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--c9b7e1d0929c09aa2f323011593f6ba24554e8c38179f16f96b092c511e73568",
  "settings": {
    "is_hidden": false
  }
}
```

Attach an external surface to the service for rendering.

Parameters:

- displayIndex: the index of the display, 0 for single display.
- externalSurface: the Surface to attach.

Returns:

- the ID of the attached Surface.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean detachSurfaceFromService(int attachId, Handler.Callback callback)",
  "lines_of_code": 1,
  "id": 44635,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--3a396e2a1539198e7ab1527f95aa6d05da1fae5768ea85856f50fe35627a7cec",
  "settings": {
    "is_hidden": false
  }
}
```

Detaches a Surface from the service by attaching ID.

Parameters:

- attachId: the ID of the attachment to detach the Surface.
- callback: a callback that will be called when detachment is complete.

Returns

- true if detachment was initiated successfully, false otherwise.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean sendData(String key, Object value)",
  "lines_of_code": 1,
  "id": 44636,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--09eadff0f1446d1e6b119c78f786e29cf84654e5cb3ae1c081db646bc2f287b3",
  "settings": {
    "is_hidden": false
  }
}
```

This method allows you to send key-value data to the ASIS Service.

Parameters

- key: A String that represents the key for the data being sent.
- value: The piece of data to be sent.

Returns

- This method returns a boolean that indicates whether the data was sent successfully.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean consoleCommand(String consoleCommand)",
  "lines_of_code": 1,
  "id": 44637,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--8fb77df47e4487b2c6372450081741d926259144a4b72b08e18b7e4730b8881b",
  "settings": {
    "is_hidden": false
  }
}
```

Sends a console command to the connected service.

Parameters

- consoleCommand: A String with a console command.

Returns

- Returns true if the message was sent successfully.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "public boolean sendTouchEvent(MotionEvent event, int attachId)",
  "lines_of_code": 1,
  "id": 44638,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--c0c5103db6df0e6a55348314779801651ffeb70e8080ff5137f9ef396a6e45bf",
  "settings": {
    "is_hidden": false
  }
}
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

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "{Android_app}/libs\n├── asisclientlib-1.0.1-debug.aar\n├── asisclientlib-1.0.1-debug.jar\n├── asiscommon-1.0.1-debug.aar\n└── asiscommon-1.0.1-debug.jar\n",
  "lines_of_code": 5,
  "id": 44639,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDYzOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--fce968f01fe63ccf8ce5830eb5776edbea0b2a56b22c5c29930d5a6ff5b6623b",
  "settings": {
    "is_hidden": false
  }
}
```

- Add import to the lig via build.gradle

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "java",
  "title": "",
  "code_preview": "android {\n \t...\n\trepositories {\n\t\tflatDir { dirs &#39;libs&#39; }\n\t}\n...\n}\n\ndef asiscommonVersion = &quot;1.0.1&quot;\ndef asisclientlibVersion = &quot;1.0.1&quot;\n",
  "lines_of_code": 16,
  "id": 44640,
  "url_signature": "eyJzbmlwcGV0X2lkIjo0NDY0MCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM4OjExKzAwOjAwIn0=--7c3e03bd7778692f73aed2d273fa445a75ca05ac19f1230e44bc0d0581b25795",
  "settings": {
    "is_hidden": false
  }
}
```

The application activity lifecycle sequence diagram:

![Image](https://dev.epicgames.com/community/api/documentation/image/4282295d-465c-4a4b-a1b8-9cd49bf866ad)
