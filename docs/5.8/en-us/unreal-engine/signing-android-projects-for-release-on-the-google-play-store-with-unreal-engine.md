# Signing Projects for Release

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/signing-android-projects-for-release-on-the-google-play-store-with-unreal-engine

> Application Version: 5.8

In the following document, we will cover what you need to do in order to get your UE mobile project ready to be released on the Google Play store.

Please keep in mind that this document will only focus on items that are relevant to getting UE based projects on the Google Play store.
If you are looking for more general information about the Google Play store, please consult the official [Google Developer Console Help](https://support.google.com/googleplay/android-developer#topic=3450986).

## Generating Key

Before you can submit or even upload your project to the Google Play store, you will need to generate a Keystore.
A keystore is a unique key that will ensure that your project will be linked to your Google Play account and no one else's.
In the following section we will go over how you generate this key as well as where it needs to be placed to ensure that your project will use it when being packaged.

1. Open a Command Line prompt window and navigate to the directory where Android Studio installed the `keytool.exe` file. This will be the `\jre\bin` folder if you are using default installation directories. ![Image](https://dev.epicgames.com/community/api/documentation/image/081c5ef5-f654-4d5e-8dac-8cb6caf9fc37) ![Image](https://dev.epicgames.com/community/api/documentation/image/39fbd168-19df-4154-af87-106234909662)
2. With the Command Line prompt window now open, input the following Command Line argument and then press the Enter key. ![Image](https://dev.epicgames.com/community/api/documentation/image/4f148bc5-57b7-4b49-aa81-4a0a5642d5ef) ![Image](https://dev.epicgames.com/community/api/documentation/image/d516ed58-c546-4b8b-a325-5695037f312e)
3. Now enter a password for your Key Store. Make sure that this is something you will remember as you will have to enter it one more time after this. For this example, we will be using **123password** for our Keystore password. ![Image](https://dev.epicgames.com/community/api/documentation/image/860bf38d-9978-407d-bc53-b4524ae6c9cf) ![Image](https://dev.epicgames.com/community/api/documentation/image/f031c8ec-715a-403a-beae-324c137f22e5)
4. Next you will need to enter a First and Last name into the Command Line window. For this example, input the name **TestGuy** and then press the Enter key. ![Image](https://dev.epicgames.com/community/api/documentation/image/ad7c12d4-f30c-4e22-a39c-97c647830f05) ![Image](https://dev.epicgames.com/community/api/documentation/image/72e0ef17-880d-46e1-89e5-1cf7fdea8f9c)
5. Now enter the name of your Organizational Unit. For this example, input the name **MyCompany** and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/d4927fe5-8896-499c-8909-3ac6fb47e9a5) ![Image](https://dev.epicgames.com/community/api/documentation/image/255d66fc-630c-4117-b16c-db97a38f239c)
6. Then enter the name of your organization. For this example, input **MyGame** and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/90439db2-ebeb-4385-aef4-a106df662bcc) ![Image](https://dev.epicgames.com/community/api/documentation/image/90f3a081-32a1-4e33-9489-9b465f06b6bd)
7. Now enter the name of the City or Locality you are in. For this example, input **MyCity** and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/d01c46f0-f93f-438d-aa95-19398446efcb) ![Image](https://dev.epicgames.com/community/api/documentation/image/6801d9f9-a05b-48e0-9f32-d8777a0e3e8d)
8. Then enter the name of the State or Province that city is located. For this example, input **NC** and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/c59e8890-cbf4-4d75-842f-4e6c81474a7e) ![Image](https://dev.epicgames.com/community/api/documentation/image/c13a4e74-ecbf-49fa-b0e8-b6e6a073a95e)
9. Now input the country code where the city and state are located. For this example, input **00** and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/ae0b33ca-1573-492a-8259-13629a7d1ca8) ![Image](https://dev.epicgames.com/community/api/documentation/image/5df5d4ac-3b2b-456c-b77f-60f7723dbb7b)
10. You will now be asked to verify that all the information that you have entered is correct. Type **Yes** or **Y** into the Command Line window and then press the Enter key to continue. ![Image](https://dev.epicgames.com/community/api/documentation/image/44d8b507-bc61-4e85-a4f4-eb97404f2df0) ![Image](https://dev.epicgames.com/community/api/documentation/image/f11f607a-cc62-48bc-99f8-085dfe4b1b4c)
11. Because we are only storing a single key into this Keystore, all you need to do next is press the Enter key when asked to enter a password. ![Image](https://dev.epicgames.com/community/api/documentation/image/de1c84da-9c37-47c8-83e4-d87c3f0b0666) ![Image](https://dev.epicgames.com/community/api/documentation/image/8c175f6b-ad89-478e-9643-2db77cea1cfd)
12. The last line in the Command Line window should now say, **[Storing ExampleKey.keystore]** if everything has been setup correctly. ![Image](https://dev.epicgames.com/community/api/documentation/image/e4e9650f-df2d-4f93-b9af-847269a6c761) ![Image](https://dev.epicgames.com/community/api/documentation/image/cff3b1de-4818-4d49-a634-d565c8ccf799)

Once the key has been created it will be placed in the `\jre\bin` folder containing `keytool.exe`.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "image",
        "image_id": 26945209,
        "caption": "",
        "alt_text": "",
        "image": {
          "id": 26945209,
          "file_name": "Keystore_Location.png",
          "file_size": 114833,
          "content_type": "image/png",
          "created_at": "2026-06-12T19:15:47.324+00:00",
          "height": 680,
          "width": 874,
          "storage_key": "9b81f90a-959a-4399-abf8-f7309e1f2ef9",
          "context": "documentation"
        },
        "storage_key": "9b81f90a-959a-4399-abf8-f7309e1f2ef9",
        "context": "documentation",
        "width": null,
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "image",
        "image_id": 26945210,
        "caption": "",
        "alt_text": "",
        "image": {
          "id": 26945210,
          "file_name": "Keystore_Location_Mac.png",
          "file_size": 250306,
          "content_type": "image/png",
          "created_at": "2026-06-12T19:15:47.572+00:00",
          "height": 680,
          "width": 874,
          "storage_key": "f5a4c13e-480c-48f2-8b52-29bb644a074d",
          "context": "documentation"
        },
        "storage_key": "f5a4c13e-480c-48f2-8b52-29bb644a074d",
        "context": "documentation",
        "width": null,
        "settings": {
          "is_hidden": false
        }
      }
    ]
  },
  "settings": {
    "is_hidden": false
  }
}
```

## Placing the Key

Once you have the key generated, it will need to be placed in the following location inside of your UE project.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "(Your Game Folder)\\Build\\Android",
  "lines_of_code": 1,
  "id": 185512,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU1MTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzozMiswMDowMCJ9--ff6e1d7f139f9bf3a4ece4ff3457f2393c17612fde5c242229626573c8d3b5e0",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "image",
        "image_id": 26945211,
        "caption": "",
        "alt_text": "",
        "image": {
          "id": 26945211,
          "file_name": "Keystore_Build_Location.png",
          "file_size": 47784,
          "content_type": "image/png",
          "created_at": "2026-06-12T19:15:47.836+00:00",
          "height": 372,
          "width": 874,
          "storage_key": "f100e5ea-971c-41a3-ac89-f91371706d42",
          "context": "documentation"
        },
        "storage_key": "f100e5ea-971c-41a3-ac89-f91371706d42",
        "context": "documentation",
        "width": null,
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "image",
        "image_id": 26945212,
        "caption": "",
        "alt_text": "",
        "image": {
          "id": 26945212,
          "file_name": "Keystore_Build_Location_Mac.png",
          "file_size": 138862,
          "content_type": "image/png",
          "created_at": "2026-06-12T19:15:47.944+00:00",
          "height": 372,
          "width": 874,
          "storage_key": "095f818d-44f4-4f7e-9909-72d78d62c625",
          "context": "documentation"
        },
        "storage_key": "095f818d-44f4-4f7e-9909-72d78d62c625",
        "context": "documentation",
        "width": null,
        "settings": {
          "is_hidden": false
        }
      }
    ]
  },
  "settings": {
    "is_hidden": false
  }
}
```

## Applying the Key

After the key has been placed in your **(Your Game Folder)\Build\Android** folder, you will need to apply it to your UE project by doing the following.

1. Inside of UE, go to **Edit > Project Settings > Platforms > Android**. ![Navigate to the Distribution Signing section](https://dev.epicgames.com/community/api/documentation/image/e4e4bdef-aa91-41c5-bb6f-784704da3f39)
2. Under the **APK Packing** section, make sure to set the **Store Version** to the number one if this is the first time you are uploading the project to the store. ![Set the Store Version of the application](https://dev.epicgames.com/community/api/documentation/image/dc8cfa73-389c-4712-943c-04e454206ec8)
3. Next under **Distribution Signing**, make sure the following fields are filled in with the Keystore information that was used above to generate the Keystore. ![Setup of the Distribution Signing section](https://dev.epicgames.com/community/api/documentation/image/26ce89c2-7825-465e-a0d6-5dd5024a44af)
4. Once all of this has been filled, go to the **Packaging** section of your project and under the **Project** section make sure that both **Full Rebuild** and **For Distribution** are enabled. ![Setup of the Project Packaging](https://dev.epicgames.com/community/api/documentation/image/cd5e0ef1-d681-4a63-a7d6-1af8a51b4c29)

## Deploying to the Google Play Store

Now all that is left is to upload your project to the Google Play store.
For a full breakdown of how to upload your project to the Google Play store, please check out the official [Google Developer Console](https://support.google.com/googleplay/android-developer#topic=3450986) help page.
