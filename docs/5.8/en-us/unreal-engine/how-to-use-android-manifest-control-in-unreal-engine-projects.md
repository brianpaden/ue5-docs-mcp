# Android Manifest Control

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-use-android-manifest-control-in-unreal-engine-projects

> Application Version: 5.8

The `AndroidManifest.xml` file is used to store various Android system permissions and settings that are set in the **Advanced APK Packaging** section of your **Projects Settings**. The following document shows how you can input commands that will be added to the `AndroidManifest.xml` file to meet the needs of your **Unreal Engine** (UE) project.

## Android Manifest Location

Before you can locate the `AndroidManifest.xml` file for your project, you will first need to either package the project or deploy the project to your Android device. Once the project has been built or deployed you will then find the `AndroidManifest.xml` file in `(YourProjectName)\\Intermediate\Android\arm64`.

![Image](https://dev.epicgames.com/community/api/documentation/image/9e8d5ceb-5da8-4bb1-b8f1-d0c2b3b7146e)

*Click for full image.*

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You should <strong>never</strong> edit the <code>AndroidManifest.xml</code> file under any circumstances. Any edits that need to be made to the <code>AndroidManifest.xml</code> file should be done inside the UE Editor in the Advanced APK Packing section.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Android Manifest Layout

In a typical `AndroidManifest.xml` file you will find the following three sections.

- **Application Definition**
- **Activity**
- **Requirements**

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Please note that the above Android Manifest file is not a working manifest file and is only shown for reference purposes.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Extra Tags for Manifest

Navigate to **Extra Tags for <manifest> node** in the **Advanced APK Packaging** section. You can add additional tags for the Manifest by clicking on the **Plus** sign icon to add a new element to the tags array and then inputting the tag or tags you want to use into the input box. For this example the following tag was used, **android:sharedUserId="Foo"**.

![Image](https://dev.epicgames.com/community/api/documentation/image/a255495c-e0d9-4e4d-83ab-4da8a5e7f223)

*Click for full image.*

Tags that are input into the **Extra Tags for <manifest> node** section will be added to the **manifest** section of the `AndroidManifest.xml` file.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "&lt;manifest xmlns:android=&quot;http://schemas.android.com/apk/res/android&quot;\n\t\tpackage=&quot;com.YourCompany.Project&quot;\n\t\tandroid:sharedUserId=&quot;Foo&quot;\n\t\tandroid:versionCode=&quot;1&quot;\n\t\tandroid:versionName=&quot;1.0&quot;&gt;",
  "lines_of_code": 5,
  "id": 185514,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU1MTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzozMyswMDowMCJ9--52371fa70aa6ccdae53c0644a0b613f2eac3ec30de1cea883b97cfdca1265b8a",
  "settings": {
    "is_hidden": false
  }
}
```

## Extra Tags for Application

Navigate to **Extra Tags for <application> node** in the **Advanced APK Packaging** section. You can add additional tags for the Application by clicking on the **Plus** sign icon to add a new element to the Application array and then inputting the tag you want to use. For this example the following tag was used, **android:hardwareAccelerated="True"**.

![Image](https://dev.epicgames.com/community/api/documentation/image/526de0d8-b960-4957-9ab1-ba96f0ef8997)

*Click for full image.*

Items that are input into the **Extra Tags for <application> node** section will be added to the **Application Definition** section of the `AndroidManifest.xml` file.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "&lt;application android:label=&quot;@string/app_name&quot;\n\t android:icon=&quot;@drawable/icon&quot;\n\t android:hardwareAccelerated=&quot;True&quot;\n\t android:hasCode=&quot;true&quot;&gt;",
  "lines_of_code": 4,
  "id": 185515,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU1MTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzozMyswMDowMCJ9--e4ab09ec05df4085cda678af027e31aa494024102da3d4c97f45ac4bfef47088",
  "settings": {
    "is_hidden": false
  }
}
```

## Extra Settings for Application

Navigate to **Extra Settings for <application> section (\n to separate lines)** in the **Advanced APK Packaging** section. You can add additional settings for the Application to use by inputting the settings you want to use into the **Extra Settings for <application>** section. If you have more than one setting you want to use, separate each setting by adding **\n**. For this example the the following two items were added, **android:banner="Foo"** and **android:vmSafeMode="True"**.

![Image](https://dev.epicgames.com/community/api/documentation/image/bfbd63b9-8c9b-4d4f-b0c9-f7600df1e5fc)

*Click for full image.*

Items that are input into the **Extra Settings for <application>** section will be added to the **Activity** section of the `AndroidManifest.xml` file.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "&lt;/activity&gt;\n\t\t&lt;activity android:name=&quot;.DownloaderActivity&quot; android:screenOrientation=&quot;sensorLandscape&quot; android:configChanges=&quot;mcc|mnc|uiMode|density|screenSize|orientation|keyboardHidden|keyboard&quot; android:theme=&quot;@style/UnrealSplashTheme&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.DepthBufferPreference&quot; android:value=&quot;0&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.bPackageDataInsideApk&quot; android:value=&quot;false&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.bVerifyOBBOnStartUp&quot; android:value=&quot;false&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.bShouldHideUI&quot; android:value=&quot;true&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.ProjectName&quot; android:value=&quot;AndroidProject&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.bHasOBBFiles&quot; android:value=&quot;true&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.epicgames.unreal.GameActivity.bSupportsVulkan&quot; android:value=&quot;true&quot; /&gt;\n\t\t&lt;meta-data android:name=&quot;com.google.android.gms.games.APP_ID&quot; android:value=&quot;@string/app_id&quot; /&gt;\n",
  "lines_of_code": 15,
  "id": 185516,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU1MTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzozMyswMDowMCJ9--3e6d9310de40b4dc408473b2868fc9e2b56f885d7d2eec82a85800847ba63958",
  "settings": {
    "is_hidden": false
  }
}
```

## Extra Tags for com.epicgames.unreal Game Activity

You can add additional tags for the **Extra Tags for com.epicgames.unreal.GameActivity activity node** by clicking on the **Plus** sign icon to add a new element to the **Extra Tags for com.epicgames.unreal.GameActivity <activity> node** array and then inputting the tag you want to use.

![Image](https://dev.epicgames.com/community/api/documentation/image/6615e288-ab02-4e9e-a7d0-3ac3007084c6)

*Click for full image.*
