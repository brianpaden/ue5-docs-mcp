# Scripting the Variant Manager Setup

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-variant-manager-setup

> Application Version: 5.8

If you've read through the [Variant Manager Overview](https://dev.epicgames.com/documentation/unreal-engine/variant-manager-template-overview?application_version=5.8), you've seen that the Variant Manager offers a Blueprint API that you can use at runtime to access information about the variant sets and variants that it contains, and to switch variants on dynamically. However, the Variant Manager also exposes a separate API that is only available to scripts that run in the Editor. You can use this Editor-only API to create new Level Variant Sets Assets and Actors, and to set them up with your scene variants programmatically.

This may be particularly useful if you need to set up scene variants in your Unreal Engine Project automatically to reflect variants or settings that you've already authored in another application. If you can export the data about those scene variants into a format that the Unreal Editor scripting systems can read, you may be able to use the methods described on this page to set up the same scene variants in Unreal Engine. This saves you the time and effort of rebuilding the same variants by hand in the Variant Manager UI. It may also be less error-prone, and more repeatable.

You can use either Blueprints or Python to script the setup of your Variant Manager.

```json
{
  "type": "switch",
  "switch_type": "programming_language",
  "switchable_blocks": {
    "blueprint": [
      {
        "type": "include",
        "excerpt_id": 2904,
        "excerpt_assignment_id": 3370,
        "blocks": [
          {
            "type": "paragraph",
            "content": "The most important nodes involved in setting up your scene variants are under the <strong>Variant Manager</strong> category in the Blueprint palette. The nodes in this category let you create new <strong>Level Variant Sets</strong> Assets, add Variant Sets and Variants to that Asset, bind Actors to Variants, and capture property values for those Actors.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "callout",
            "callout_type": "note",
            "blocks": [
              {
                "type": "paragraph",
                "content": "You can't currently use the Editor scripting API to set up a bound Actor with a <strong>Function Caller</strong> as described in <a data-document-id=\"3224323\" href=\"https://dev.epicgames.com/documentation/unreal-engine/calling-functions-on-variant-activation?application_version=5.8\">Calling Functions on Variant Activation</a>. You can only use the scripting API to capture and set property values on bound Actors.",
                "settings": {
                  "is_hidden": false
                }
              }
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The following table describes some of the nodes you might use most frequently:",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Blueprint Name",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Description",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Create Level Variant Sets Asset</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Creates a new, empty <strong>Level Variant Sets</strong> Asset in the Content Browser, with the specified name and path.",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "callout",
                    "callout_type": "tip",
                    "blocks": [
                      {
                        "type": "paragraph",
                        "content": "Always make sure your path begins with <code>/Game/</code> to save your new asset in your project's content folder.",
                        "settings": {
                          "is_hidden": false
                        }
                      }
                    ],
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Add Variant Set</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Adds the specified Variant Set to the Level Variant Sets Asset. This is the equivalent to clicking the <strong>+ Variant Set</strong> button in the Variant Manager UI. See the tip below for instructions on how to create a new Variant Set from scratch.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Add Actor Binding</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Adds the specified Actor to the specified Variant. This is the equivalent of dragging the Actor from the <strong>World Outliner</strong> and dropping it on to the Variant in the Variant Manager UI.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Get Capturable Properties</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Returns the names of all the properties that the Variant Manager can control for the specified Actor. You can use any of these values when you call the <strong>Capture Property</strong> node.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Capture Property</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Saves the value of the property you specify for an Actor in the specified Variant.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Add Variant</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Adds the specified Variant as a child of the specified Variant Set.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "callout",
            "callout_type": "tip",
            "blocks": [
              {
                "type": "paragraph",
                "content": "If you need to create a new Variant Set to add to a Level Variant Sets Asset, or create a new Variant to add to a Variant Set, use you can use the <strong>Construct Object from Class</strong> node. In the first input, specify the <strong>VariantSet</strong> or <strong>Variant</strong> class, depending on which one you need to create. In the second <strong>Outer</strong> input, always use the Level Variant Sets Asset that you're setting up. Finally, pass the output value to your <strong>Add</strong> node.",
                "settings": {
                  "is_hidden": false
                }
              },
              {
                "type": "paragraph",
                "content": "For example, this snippet creates a new Variant Set and adds it to the Asset, then creates a new Variant and adds it to that new Variant Set:",
                "settings": {
                  "is_hidden": false
                }
              },
              {
                "type": "code_snippet",
                "description": "",
                "snippet_type": "blueprint",
                "title": "context_graph",
                "code_preview": "[INCLUDE:working-with-content/working-with-scene-variants-in-unreal-engine/Scripting/blueprint-graph-tip#BlueprintTipExample]",
                "lines_of_code": 1,
                "id": 186679,
                "url_signature": "eyJzbmlwcGV0X2lkIjoxODY2NzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNiswMDowMCJ9--b76853f5de93bf69ba27cf86b599c5a19e1838efc7dff40bd39e5831ad0411c0",
                "settings": {
                  "is_hidden": false
                }
              }
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "header",
            "content": "Blueprint Example",
            "level": 3,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The following graph from an Editor Utility Widget shows how to set up the Variant Manager programmatically. First it creates a new Actor to work with. Then, it creates a new Level Variant Sets Asset, and sets it up with a new Variant Set. Finally, it adds two Variants to that Variant Set: one where the Actor is visible, and another where the Actor is hidden.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "code_snippet",
            "description": "",
            "snippet_type": "blueprint",
            "title": "context_graph",
            "code_preview": "[INCLUDE:working-with-content/working-with-scene-variants-in-unreal-engine/Scripting/blueprint-graph-example#BlueprintExample]",
            "lines_of_code": 1,
            "id": 186680,
            "url_signature": "eyJzbmlwcGV0X2lkIjoxODY2ODAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNiswMDowMCJ9--68c6030b574e4eba0a0b82adf6a9bcd3133d36153967116335425a8e167c4383",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "After you run this example, you'll see a new cube created at the origin point of the Level. You'll also have a new Level Variant Sets Asset that lets you show and hide that cube by switching its Variants.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "yWLn",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "python": [
      {
        "type": "include",
        "excerpt_id": 2905,
        "excerpt_assignment_id": 3371,
        "blocks": [
          {
            "type": "paragraph",
            "content": "The most important class involved in setting up your scene variants is <code>unreal.VariantManagerLibrary</code>. This class lets you create new <strong>Level Variant Sets</strong> Assets, add Variant Sets and Variants to that Asset, bind Actors to Variants, and capture property values for those Actors.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "callout",
            "callout_type": "note",
            "blocks": [
              {
                "type": "paragraph",
                "content": "You can't currently use the Editor scripting API to set up a bound Actor with a <strong>Function Caller</strong> as described in <a data-document-id=\"3224323\" href=\"https://dev.epicgames.com/documentation/unreal-engine/calling-functions-on-variant-activation?application_version=5.8\">Calling Functions on Variant Activation</a>. You can only use the scripting API to capture and set property values on bound Actors.",
                "settings": {
                  "is_hidden": false
                }
              }
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The following table describes the functions you'll use most often. For details on these and other functions offered by the <code>VariantManagerLibrary</code>, see the <a href=\"https://docs.unrealengine.com/PythonAPI\">Python API Reference</a>.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.create_level_variant_sets_asset(asset_name, asset_path)</code>\nCreates a new, empty <strong>Level Variant Sets</strong> Asset in the Content Browser, with the specified name and path.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.add_variant_set(level_variant_sets, variant_set)</code>\nAdds the specified Variant Set to the Level Variant Sets Asset.\nThis is the equivalent to clicking the <strong>+ Variant Set</strong> button in the Variant Manager UI.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.add_actor_binding(variant, actor)</code>\nAdds the specified Actor to the specified Variant. This is the equivalent of dragging the Actor from the <strong>World Outliner</strong> and dropping it on to the Variant in the Variant Manager UI.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.get_capturable_properties(actor_or_class)</code>\nReturns the names of all the properties that the Variant Manager can control for the specified Actor. You can use any of these values when you call <code>capture_property()</code>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.capture_property(variant, actor, property_path)</code>\nSaves the value of the property you specify for an Actor in the specified Variant.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<code>unreal.VariantManagerLibrary.add_variant(variant_set, variant)</code>\nAdds the specified Variant as a child of the specified Variant Set.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "header",
            "content": "Python Example",
            "level": 3,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The following example shows how to set up a new <strong>Level Variant Sets</strong> Asset from scratch.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "It first sets up a scene consisting of cubes and spheres, then sets up the Variant Manager to change the positions and visibility of those Actors.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "code_snippet",
            "description": "",
            "snippet_type": "cpp_programming",
            "title": "",
            "code_preview": "import math\nimport unreal\n\n# This section of the script sets up a basic starting scene that contains 10 parent Actors.\n# Each parent Actor has two child Actors in the scene hierarchy: a sphere and a cube.\nsphere_mesh = unreal.EditorAssetLibrary.load_asset(&#39;/Engine/BasicShapes/Sphere&#39;)\ncube_mesh = unreal.EditorAssetLibrary.load_asset(&#39;/Engine/BasicShapes/Cube&#39;)\n\nparent_actors = []\nsphere_actors = []\n",
            "lines_of_code": 100,
            "id": 186681,
            "url_signature": "eyJzbmlwcGV0X2lkIjoxODY2ODEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNiswMDowMCJ9--4948282ef3fd00aec367f880173a33d2431072be89338c2e2e45a9b9e1b07611",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The result is as follows: two Variant Sets, each with two Variants.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_list",
            "style": "unordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "The first Variant Set switches the positions of the Actors in 3D space to arrange them into a straight line or a circle.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "The second Variant Set swaps the Actors between a cube mesh and a spherical mesh.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "qXLX",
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
