# Audio Glossary

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-glossary-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "glossary",
  "tags": [
    "audio-glossary"
  ],
  "glossary_terms": [
    {
      "id": 3947699,
      "hash_id": "45E3Ye",
      "slug": "adaptive-differential-pulsecode-modulation-adpcm",
      "title": "adaptive differential pulse-code modulation (ADPCM)",
      "seo_slug": "adaptive-differential-pulsecode-modulation-adpcm",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio codec that converts analog signals into digital information by quantizing the differences between the actual analog signal and a predicted signal.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10477,
        "name": "adaptive-differential-pulsecode-modulation-adpcm",
        "previous_names": [
          "adaptive-differential-pulsecode-modulation-adpcm"
        ]
      }
    },
    {
      "id": 3947700,
      "hash_id": "E6M4No",
      "slug": "air-absorption",
      "title": "air absorption",
      "seo_slug": "air-absorption",
      "blocks": [
        {
          "type": "paragraph",
          "content": "As sound travels through the air, high frequencies are absorbed more than lower frequencies. The amount of this absorption can vary with temperature and humidity. In UE, air absorption can be modeled under a sound's attenuation settings to create a more realistic decay as a listener moves away from a source.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10478,
        "name": "air-absorption",
        "previous_names": [
          "air-absorption"
        ]
      }
    },
    {
      "id": 3947701,
      "hash_id": "1X5Krw",
      "slug": "ambient-sound-actor",
      "title": "ambient sound actor",
      "seo_slug": "ambient-sound-actor",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An actor that can be placed directly into the level editor and contains an audio component.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10479,
        "name": "ambient-sound-actor",
        "previous_names": [
          "ambient-sound-actor"
        ]
      }
    },
    {
      "id": 3947702,
      "hash_id": "WdGxNB",
      "slug": "ambisonics",
      "title": "ambisonics",
      "seo_slug": "ambisonics",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A spherical audio format that involves placing an array of coincident soundfield or ambisonic microphones during the recording process. Raw ambisonic recordings, also known as B-format, must be decoded to be used. UE supports FuMA and Ambix first-order ambisonic formats.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10480,
        "name": "ambisonics",
        "previous_names": [
          "ambisonics"
        ]
      }
    },
    {
      "id": 3947703,
      "hash_id": "6WG45m",
      "slug": "amplitude",
      "title": "amplitude",
      "seo_slug": "amplitude",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The relative strength of sound waves (transmitted vibrations) that is perceived as loudness or volume. Amplitude is measured in decibels (dB), which refers to the sound pressure level or intensity.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10481,
        "name": "amplitude",
        "previous_names": [
          "amplitude"
        ]
      }
    },
    {
      "id": 3947704,
      "hash_id": "JnXVmD",
      "slug": "attack-time",
      "title": "attack time",
      "seo_slug": "attack-time",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Refers to how quickly an effect or process is applied to a signal. This is often represented in milliseconds (ms).",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10482,
        "name": "attack-time",
        "previous_names": [
          "attack-time"
        ]
      }
    },
    {
      "id": 3947705,
      "hash_id": "YLeaw5",
      "slug": "attenuation",
      "title": "attenuation",
      "seo_slug": "attenuation",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A decrease in the volume and quality of a sound. In UE, sound attenuation can be set on any sound and includes options for distance attenuation, air absorption, spatialization, reverb, occlusion, focus, priority, and submix sends.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10483,
        "name": "attenuation",
        "previous_names": [
          "attenuation"
        ]
      }
    },
    {
      "id": 3947706,
      "hash_id": "K3dxly",
      "slug": "audio-bus",
      "title": "audio bus",
      "seo_slug": "audio-bus",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An asset type that operates similarly to a patch cable by providing a signal path that combines individual audio signals into a single asset. Audio buses function similarly to sound submixes but do not have a graph, are not audible by default, and cannot have digital signal processing (DSP) effects applied to them directly.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10484,
        "name": "audio-bus",
        "previous_names": [
          "audio-bus"
        ]
      }
    },
    {
      "id": 3947707,
      "hash_id": "PwKzla",
      "slug": "audio-component",
      "title": "audio component",
      "seo_slug": "audio-component",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Attaches to an actor to provide a sound source.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10485,
        "name": "audio-component",
        "previous_names": [
          "audio-component"
        ]
      }
    },
    {
      "id": 3947708,
      "hash_id": "XAGa3Q",
      "slug": "audio-gameplay-volume",
      "title": "audio gameplay volume",
      "seo_slug": "audio-gameplay-volume",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An extensible, modular component approach for area-based sound processing. This system is intended to replace Audio Volumes.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10486,
        "name": "audio-gameplay-volume",
        "previous_names": [
          "audio-gameplay-volume"
        ]
      }
    },
    {
      "id": 3947709,
      "hash_id": "3epX5a",
      "slug": "audio-gameplay-volume-proxy",
      "title": "audio gameplay volume proxy",
      "seo_slug": "audio-gameplay-volume-proxy",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A component type used to interact with the Audio Gameplay Volume system without a traditional Audio Gameplay Volume object.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10487,
        "name": "audio-gameplay-volume-proxy",
        "previous_names": [
          "audio-gameplay-volume-proxy"
        ]
      }
    },
    {
      "id": 3947711,
      "hash_id": "45E3Yb",
      "slug": "audio-mixer",
      "title": "Audio Mixer",
      "seo_slug": "audio-mixer",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The Audio Mixer is the multi-platform audio renderer in UE.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10494,
        "name": "audio-mixer",
        "previous_names": [
          "audio-mixer"
        ]
      }
    },
    {
      "id": 3947712,
      "hash_id": "MpnxX0",
      "slug": "audio-modulation-definition",
      "title": "Audio Modulation Glossary",
      "seo_slug": "audio-modulation-definition",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio engine system for controlling audio parameters from Blueprint and Component Systems. This system is intended to replace Sound Class Mixes.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10502,
        "name": "audio-modulation-definition",
        "previous_names": [
          "audio-modulation",
          "audio-modulation-definition"
        ]
      }
    },
    {
      "id": 3947713,
      "hash_id": "GVOqY3",
      "slug": "audio-synesthesia",
      "title": "Audio Synesthesia",
      "seo_slug": "audio-synesthesia",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A plugin that exposes automatically extracted audio metadata for gameplay scripting with Blueprint. This feature can be used to drive animations, effects, and other elements tightly coupled to sounds.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10503,
        "name": "audio-synesthesia",
        "previous_names": [
          "audio-synesthesia"
        ]
      }
    },
    {
      "id": 3947714,
      "hash_id": "wYordB",
      "slug": "audio-volume",
      "title": "audio volume",
      "seo_slug": "audio-volume",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A volume actor that can be placed in the level editor to control effects on sound objects inside and outside of a spatialized area. This system is intended to be replaced by Audio Gameplay Volumes.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10504,
        "name": "audio-volume",
        "previous_names": [
          "audio-volume"
        ]
      }
    },
    {
      "id": 3947710,
      "hash_id": "eJkabg",
      "slug": "audiolink-api",
      "title": "AudioLink (API)",
      "seo_slug": "audiolink-api",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An API that connects Unreal Audio Engine to external software, such as other audio engines.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10493,
        "name": "audiolink-api",
        "previous_names": [
          "audiolink-api"
        ]
      }
    },
    {
      "id": 3947715,
      "hash_id": "mJPKb4",
      "slug": "band-pass-filter-bpf",
      "title": "band pass filter (BPF)",
      "seo_slug": "band-pass-filter-bpf",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A filter that passes frequencies within a given range and attenuates frequencies outside of that range.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10505,
        "name": "band-pass-filter-bpf",
        "previous_names": [
          "band-pass-filter-bpf"
        ]
      }
    },
    {
      "id": 3947716,
      "hash_id": "vvarOA",
      "slug": "binaural-audio",
      "title": "binaural audio",
      "seo_slug": "binaural-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Audio that has been recorded in such a way as to consider the position of a person's ears and shoulders or has been synthesized using HRTFs (Head-Related Transfer Functions). It is intended to be more realistic but requires headphones for accurate playback.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10506,
        "name": "binaural-audio",
        "previous_names": [
          "binaural-audio"
        ]
      }
    },
    {
      "id": 3947717,
      "hash_id": "05PYXm",
      "slug": "bink-audio",
      "title": "Bink Audio",
      "seo_slug": "bink-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A performance-oriented audio codec that is capable of perceptually lossless 10:1 compression with decode speeds closer to ADPCM than MP3 or Vorbis.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10507,
        "name": "bink-audio",
        "previous_names": [
          "bink-audio"
        ]
      }
    },
    {
      "id": 3947718,
      "hash_id": "xOK8ne",
      "slug": "bit-crusher",
      "title": "bit crusher",
      "seo_slug": "bit-crusher",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio effect that produces distortion by reducing the resolution or bandwidth of digital audio data.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10508,
        "name": "bit-crusher",
        "previous_names": [
          "bit-crusher"
        ]
      }
    },
    {
      "id": 3947719,
      "hash_id": "rbo4dO",
      "slug": "bit-depth",
      "title": "bit depth",
      "seo_slug": "bit-depth",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The number of bits per sample in a digital signal. Audio files with higher bit depths will have a higher resolution. The audio engine supports importing 16-bit files on all editor platforms, and supports 24-bit files on Windows.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10509,
        "name": "bit-depth",
        "previous_names": [
          "bit-depth"
        ]
      }
    },
    {
      "id": 3947720,
      "hash_id": "Nz6lde",
      "slug": "bit-rate",
      "title": "bit rate",
      "seo_slug": "bit-rate",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The amount of bits a digital audio file contains per second. It's most commonly used to convey the quality of compressed audio formats, such as MP3. For example, a 320 Kbps bit rate recording is processed at 320,000 bits per second.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10510,
        "name": "bit-rate",
        "previous_names": [
          "bit-rate"
        ]
      }
    },
    {
      "id": 3947721,
      "hash_id": "V6dAPq",
      "slug": "codec",
      "title": "codec",
      "seo_slug": "codec",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A device or computer program that encodes or decodes a data stream or signal. The term codec is a portmanteau of coder/decoder.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10511,
        "name": "codec",
        "previous_names": [
          "codec"
        ]
      }
    },
    {
      "id": 3947722,
      "hash_id": "l48Y6m",
      "slug": "compression-format",
      "title": "compression format",
      "seo_slug": "compression-format",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Any digital audio format that reduces the amount of data from the recorded signal. Compression formats may be lossy or lossless.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10512,
        "name": "compression-format",
        "previous_names": [
          "compression-format"
        ]
      }
    },
    {
      "id": 3947723,
      "hash_id": "zXlr1j",
      "slug": "compressor",
      "title": "compressor",
      "seo_slug": "compressor",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Reduces the overall dynamic range of a piece of audio by detecting when it exceeds a specified threshold and then attenuating it by a specified amount (the ratio).",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10513,
        "name": "compressor",
        "previous_names": [
          "compressor"
        ]
      }
    },
    {
      "id": 3947724,
      "hash_id": "QPKnWw",
      "slug": "control-bus",
      "title": "control bus",
      "seo_slug": "control-bus",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A modulation source that can be added to an audio source or effect. Assets sent to the same control bus can be modulated as a group by using a control bus mix.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10514,
        "name": "control-bus",
        "previous_names": [
          "control-bus"
        ]
      }
    },
    {
      "id": 3947725,
      "hash_id": "o3KX23",
      "slug": "control-bus-mix",
      "title": "control bus mix",
      "seo_slug": "control-bus-mix",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An array of mix stages used to drive values utilized by Control Buses.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10515,
        "name": "control-bus-mix",
        "previous_names": [
          "control-bus-mix"
        ]
      }
    },
    {
      "id": 3947726,
      "hash_id": "26KP1K",
      "slug": "convolution-reverb",
      "title": "convolution reverb",
      "seo_slug": "convolution-reverb",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A type of reverberation effect that uses digital recordings of physical spaces or other reverb effects, known as impulse responses, to recreate the reverb.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10516,
        "name": "convolution-reverb",
        "previous_names": [
          "convolution-reverb"
        ]
      }
    },
    {
      "id": 3947727,
      "hash_id": "pPvqVo",
      "slug": "delay-audio",
      "title": "delay (audio)",
      "seo_slug": "delay-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio signal processing technique that records an input signal to a storage medium and then plays it back after a set period of time.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10517,
        "name": "delay-audio",
        "previous_names": [
          "delay",
          "delay-audio"
        ]
      }
    },
    {
      "id": 3947728,
      "hash_id": "yBOrVE",
      "slug": "digital-signal-processing-dsp",
      "title": "digital signal processing (DSP)",
      "seo_slug": "digital-signal-processing-dsp",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Any computation manipulation applied to a digital signal, such as audio or video signals. DSP is often applied to audio analysis or to create audio effects, such as delay or reverb.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10518,
        "name": "digital-signal-processing-dsp",
        "previous_names": [
          "digital-signal-processing-dsp"
        ]
      }
    },
    {
      "id": 3947729,
      "hash_id": "jM3688",
      "slug": "dry-level",
      "title": "dry level",
      "seo_slug": "dry-level",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The volume of the unprocessed audio before any effects or processing.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10519,
        "name": "dry-level",
        "previous_names": [
          "dry-level"
        ]
      }
    },
    {
      "id": 3947730,
      "hash_id": "5l1eJ5",
      "slug": "envelope-follower",
      "title": "envelope follower",
      "seo_slug": "envelope-follower",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Follows the amplitude shape of the incoming signal and sends out a control value based on that shape.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10520,
        "name": "envelope-follower",
        "previous_names": [
          "envelope-follower"
        ]
      }
    },
    {
      "id": 3947731,
      "hash_id": "Bx3XPG",
      "slug": "equalization-eq",
      "title": "equalization (EQ)",
      "seo_slug": "equalization-eq",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The process of adjusting the volume of different frequency bands within an audio signal.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10521,
        "name": "equalization-eq",
        "previous_names": [
          "equalization-eq"
        ]
      }
    },
    {
      "id": 3947732,
      "hash_id": "D3peVr",
      "slug": "filter",
      "title": "filter",
      "seo_slug": "filter",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Audio filters are designed to amplify or attenuate a specific range of frequencies. Filters can be used for noise reduction, color, or effect. Low-pass, high-pass, and band-pass are common types of filters.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10522,
        "name": "filter",
        "previous_names": [
          "filter"
        ]
      }
    },
    {
      "id": 3947733,
      "hash_id": "8JPG38",
      "slug": "foley",
      "title": "Foley",
      "seo_slug": "foley",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The art of performing sound effects to match movement in a film or interactive experience. Footsteps and cloth movement sounds are common examples of foley.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10523,
        "name": "foley",
        "previous_names": [
          "foley"
        ]
      }
    },
    {
      "id": 3947734,
      "hash_id": "akxn6r",
      "slug": "frequency",
      "title": "frequency",
      "seo_slug": "frequency",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The rate at which a vibration occurs that constitutes a wave, either in a material (as in sound waves) or in an electromagnetic field (as in radio waves and light). Frequency is measured in Hertz (Hz). An audio frequency or audible frequency is a periodic vibration whose frequency is in the band audible to the average human (20–20,000 Hz). It is the property of sound that most determines pitch.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10524,
        "name": "frequency",
        "previous_names": [
          "frequency"
        ]
      }
    },
    {
      "id": 3947735,
      "hash_id": "ndvPXe",
      "slug": "gain",
      "title": "gain",
      "seo_slug": "gain",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The amount of amplification applied to a signal by any process that increases its strength. Gain can be measured linearly or in decibels (dB).",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10525,
        "name": "gain",
        "previous_names": [
          "gain"
        ]
      }
    },
    {
      "id": 3947736,
      "hash_id": "LeqxdL",
      "slug": "highpass-filter-hpf",
      "title": "high-pass filter (HPF)",
      "seo_slug": "highpass-filter-hpf",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Passes frequencies above a given cutoff frequency to pass through while attenuating frequencies below it.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10526,
        "name": "highpass-filter-hpf",
        "previous_names": [
          "highpass-filter-hpf"
        ]
      }
    },
    {
      "id": 3947737,
      "hash_id": "dK4aLk",
      "slug": "limiter",
      "title": "limiter",
      "seo_slug": "limiter",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A type of compressor with a very high ratio. A limiter is often used to control spikes in loudness in an audio signal and prevent unwanted distortion.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10527,
        "name": "limiter",
        "previous_names": [
          "limiter"
        ]
      }
    },
    {
      "id": 3947738,
      "hash_id": "OnzlEp",
      "slug": "listener",
      "title": "listener",
      "seo_slug": "listener",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A microphone-like decisive point that \"hears\" sound from a particular point. In UE, this is on the camera by default.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10528,
        "name": "listener",
        "previous_names": [
          "listener"
        ]
      }
    },
    {
      "id": 3947739,
      "hash_id": "gwyEjE",
      "slug": "lowpass-filter-lpf",
      "title": "low-pass filter (LPF)",
      "seo_slug": "lowpass-filter-lpf",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Passes frequencies below a given cutoff frequency to pass through, while attenuating frequencies above it.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10529,
        "name": "lowpass-filter-lpf",
        "previous_names": [
          "lowpass-filter-lpf"
        ]
      }
    },
    {
      "id": 3947740,
      "hash_id": "AXMPx2",
      "slug": "metasound",
      "title": "MetaSound",
      "seo_slug": "metasound",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A high-performance audio system that provides audio designers with complete control over a digital signal processing (DSP) graph for the generation of sound sources.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10530,
        "name": "metasound",
        "previous_names": [
          "metasound"
        ]
      }
    },
    {
      "id": 3947741,
      "hash_id": "kd8Jea",
      "slug": "modulation-destination",
      "title": "modulation destination",
      "seo_slug": "modulation-destination",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Any endpoint that provides a modifiable float value to an audio source or effect.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10531,
        "name": "modulation-destination",
        "previous_names": [
          "modulation-destination"
        ]
      }
    },
    {
      "id": 3947742,
      "hash_id": "b8raJN",
      "slug": "modulation-parameter",
      "title": "modulation parameter",
      "seo_slug": "modulation-parameter",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A modulation parameter provides context for how a value associated with a control bus is displayed, mixed, and transformed to and from unit and normalized (unitless) [0.0, 1.0] values. For example, the volume default modulation parameter has a default value of 1.0f in normalized space (0 dB in unit space), and when mixed multiplicatively, this leads to no change in the output.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10532,
        "name": "modulation-parameter",
        "previous_names": [
          "modulation-parameter"
        ]
      }
    },
    {
      "id": 3947743,
      "hash_id": "q0veXw",
      "slug": "modulation-source-audio",
      "title": "modulation source (audio)",
      "seo_slug": "modulation-source-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Any audio source that modulates a parameter.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10533,
        "name": "modulation-source-audio",
        "previous_names": [
          "modulation-source",
          "modulation-source-audio"
        ]
      }
    },
    {
      "id": 3947744,
      "hash_id": "E6M4ro",
      "slug": "nonspatialized-audio",
      "title": "non-spatialized audio",
      "seo_slug": "nonspatialized-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Sound that is not panned in respect to the listener's position. Music, UI sounds, and narration are often non-spatialized. Also known as 2D audio.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10534,
        "name": "nonspatialized-audio",
        "previous_names": [
          "nonspatialized-audio"
        ]
      }
    },
    {
      "id": 3947745,
      "hash_id": "1X5KEw",
      "slug": "ogg-vorbis",
      "title": "Ogg Vorbis",
      "seo_slug": "ogg-vorbis",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An open-source audio compression format developed as a replacement for proprietary digital audio encoding formats, such as MP3, VQF, and AAC.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10535,
        "name": "ogg-vorbis",
        "previous_names": [
          "ogg-vorbis"
        ]
      }
    },
    {
      "id": 3947746,
      "hash_id": "WdGxMB",
      "slug": "oneshot-audio",
      "title": "one-shot (audio)",
      "seo_slug": "oneshot-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A non-looping sound.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10536,
        "name": "oneshot-audio",
        "previous_names": [
          "oneshot",
          "oneshot-audio"
        ]
      }
    },
    {
      "id": 3947747,
      "hash_id": "6WG4zm",
      "slug": "panning-audio",
      "title": "panning (audio)",
      "seo_slug": "panning-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The processes in which a sound source is positioned in a stereo or surround field.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10537,
        "name": "panning-audio",
        "previous_names": [
          "panning",
          "panning-audio"
        ]
      }
    },
    {
      "id": 3947748,
      "hash_id": "JnXVqD",
      "slug": "phase-audio",
      "title": "phase (audio)",
      "seo_slug": "phase-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Audio waveforms are cyclical; that is, they proceed through regular cycles or repetitions. Phase is defined as how far along its cycle a given waveform is. The phase measurement is given in degrees, with 360 degrees being one complete cycle.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10538,
        "name": "phase-audio",
        "previous_names": [
          "phase",
          "phase-audio"
        ]
      }
    },
    {
      "id": 3947749,
      "hash_id": "YLea45",
      "slug": "pulsecode-modulation-pcm",
      "title": "pulse-code modulation (PCM)",
      "seo_slug": "pulsecode-modulation-pcm",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio codec that converts analog signals into digital information by sampling and quantizing an analog signal.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10539,
        "name": "pulsecode-modulation-pcm",
        "previous_names": [
          "pulsecode-modulation-pcm"
        ]
      }
    },
    {
      "id": 3947750,
      "hash_id": "K3dxpy",
      "slug": "quartz",
      "title": "Quartz",
      "seo_slug": "quartz",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An audio engine system for sample-accurate scheduling of audio events.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10540,
        "name": "quartz",
        "previous_names": [
          "quartz"
        ]
      }
    },
    {
      "id": 3947751,
      "hash_id": "PwKz1a",
      "slug": "release-time",
      "title": "release time",
      "seo_slug": "release-time",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Refers to how quickly a signal returns to an unprocessed state after an effect or process has been applied to a signal.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10541,
        "name": "release-time",
        "previous_names": [
          "release-time"
        ]
      }
    },
    {
      "id": 3947752,
      "hash_id": "XAGawQ",
      "slug": "reverberation-reverb",
      "title": "reverberation (reverb)",
      "seo_slug": "reverberation-reverb",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The persistence of a sound after the sound is produced. Reverb is created when a sound is reflected off of a surface causing reflections to build up and they decay as the reflections are absorbed by the surfaces of the objects around it. Reverb is often characterized as \"echo\". However, the effect can be much more subtle. Reverb provides acoustic information about the size and shape of a space. Unreal Engine has a reverb effect asset type, a simple reverb submix effect, and a convolution reverb effect.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10542,
        "name": "reverberation-reverb",
        "previous_names": [
          "reverberation-reverb"
        ]
      }
    },
    {
      "id": 3947753,
      "hash_id": "3epXWa",
      "slug": "sample-rate",
      "title": "sample rate",
      "seo_slug": "sample-rate",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The number of samples per second taken from a continuous signal to make a discrete or digital signal.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10543,
        "name": "sample-rate",
        "previous_names": [
          "sample-rate"
        ]
      }
    },
    {
      "id": 3947754,
      "hash_id": "eJkaPg",
      "slug": "semitone",
      "title": "semitone",
      "seo_slug": "semitone",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The smallest interval used in classical Western music, which is equal to a twelfth of an octave or half a tone.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10544,
        "name": "semitone",
        "previous_names": [
          "semitone"
        ]
      }
    },
    {
      "id": 3947755,
      "hash_id": "45E36b",
      "slug": "sound-class",
      "title": "sound class",
      "seo_slug": "sound-class",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An organizational asset type for grouping multiple sounds together. Sound classes contain some routing options required for sending sounds to the master reverb submix.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10545,
        "name": "sound-class",
        "previous_names": [
          "sound-class"
        ]
      }
    },
    {
      "id": 3947756,
      "hash_id": "Mpnxd0",
      "slug": "sound-class-mix",
      "title": "sound class mix",
      "seo_slug": "sound-class-mix",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An asset type that a user can use to group multiple sounds together and then alter the parameters of all relevant Sound Waves at once. This is intended to be replaced by the Audio Modulation system.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10546,
        "name": "sound-class-mix",
        "previous_names": [
          "sound-class-mix"
        ]
      }
    },
    {
      "id": 3947757,
      "hash_id": "GVOqw3",
      "slug": "sound-concurrency",
      "title": "sound concurrency",
      "seo_slug": "sound-concurrency",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Defines the limits of how many sounds a given group can play simultaneously and what to do when that limit is reached. The primary cost for an audio engine is decoding and rendering sound sources, so one of the primary tools for reducing CPU cost is limiting the number of sounds that can play simultaneously.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10547,
        "name": "sound-concurrency",
        "previous_names": [
          "sound-concurrency"
        ]
      }
    },
    {
      "id": 3947759,
      "hash_id": "mJPKo4",
      "slug": "sound-occlusion",
      "title": "sound occlusion",
      "seo_slug": "sound-occlusion",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Simulates the effect of sound reduction in high-frequency content or amplitude due to object interference between a source and a listener. An example is hearing a person talking in the room next to the one you're in. In UE, occlusion can be set in the Sound Attenuation settings.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10549,
        "name": "sound-occlusion",
        "previous_names": [
          "sound-occlusion"
        ]
      }
    },
    {
      "id": 3947761,
      "hash_id": "05PY8m",
      "slug": "sound-submix",
      "title": "sound submix",
      "seo_slug": "sound-submix",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A digital signal processing (DSP) graph used to mix audio generated from individual sounds into a single output buffer and efficiently apply effects to multiple sound sources simultaneously.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10552,
        "name": "sound-submix",
        "previous_names": [
          "sound-submix"
        ]
      }
    },
    {
      "id": 3947762,
      "hash_id": "xOK8Ve",
      "slug": "sound-wave",
      "title": "sound wave",
      "seo_slug": "sound-wave",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A fundamental audio asset that is created upon importing an audio file into the editor. Sound waves can be added to audio components, MetaSound graphs, and sound cues.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10553,
        "name": "sound-wave",
        "previous_names": [
          "sound-wave"
        ]
      }
    },
    {
      "id": 3947760,
      "hash_id": "vvarJA",
      "slug": "soundscape",
      "title": "soundscape",
      "seo_slug": "soundscape",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A system that procedurally generates ambient sounds as the player moves around a level.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10551,
        "name": "soundscape",
        "previous_names": [
          "soundscape"
        ]
      }
    },
    {
      "id": 3947763,
      "hash_id": "rbo4EO",
      "slug": "source",
      "title": "source (audio)",
      "seo_slug": "source",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The origin of a sound.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10554,
        "name": "source",
        "previous_names": [
          "source"
        ]
      }
    },
    {
      "id": 3947764,
      "hash_id": "Nz6l3e",
      "slug": "source-bus",
      "title": "source bus",
      "seo_slug": "source-bus",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Mixes together multiple sources into a single audio buffer, which can be used as a source within the level. Source buses function similarly to an aux bus in a mixer.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10555,
        "name": "source-bus",
        "previous_names": [
          "source-bus"
        ]
      }
    },
    {
      "id": 3947765,
      "hash_id": "V6dAMq",
      "slug": "source-effect",
      "title": "source effect",
      "seo_slug": "source-effect",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A digital signal processing (DSP) effect, such as flanger or delay, which can be added to a Source Effect Preset Chain to define a sequence of per-source effects. Source effects function similarly to an insert effect on a mixing console.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10556,
        "name": "source-effect",
        "previous_names": [
          "source-effect"
        ]
      }
    },
    {
      "id": 3947766,
      "hash_id": "l48YKm",
      "slug": "spatialization-audio",
      "title": "spatialization (audio)",
      "seo_slug": "spatialization-audio",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The simulation of location-based sound phenomena such as orientation, attenuation, propagation, obstruction, and reverb.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10557,
        "name": "spatialization-audio",
        "previous_names": [
          "spatialization",
          "spatialization-audio"
        ]
      }
    },
    {
      "id": 3947767,
      "hash_id": "zXlroj",
      "slug": "stinger",
      "title": "stinger",
      "seo_slug": "stinger",
      "blocks": [
        {
          "type": "paragraph",
          "content": "A short musical phrase that's played on top of the music to signal a game event to the player. Stingers are often played when a goal is reached, a player dies, or treasure is found.&nbsp;In addition to music, stingers can also incorporate voiceover or sound effects.",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "<br>",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10558,
        "name": "stinger",
        "previous_names": [
          "stinger"
        ]
      }
    },
    {
      "id": 3947768,
      "hash_id": "QPKn2w",
      "slug": "voice",
      "title": "voice",
      "seo_slug": "voice",
      "blocks": [
        {
          "type": "paragraph",
          "content": "An active sound source. The maximum number of concurrent voices can be managed in the Project Settings.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10559,
        "name": "voice",
        "previous_names": [
          "voice"
        ]
      }
    },
    {
      "id": 3947769,
      "hash_id": "o3KXO3",
      "slug": "wavetables",
      "title": "wave tables",
      "seo_slug": "wavetables",
      "blocks": [
        {
          "type": "paragraph",
          "content": "WaveTables store periodic wave data in lookup tables and provide a way to perform wavetable synthesis and sampling in MetaSounds.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10560,
        "name": "wavetables",
        "previous_names": [
          "wavetables"
        ]
      }
    },
    {
      "id": 3947770,
      "hash_id": "26KP8K",
      "slug": "wet-level",
      "title": "wet level",
      "seo_slug": "wet-level",
      "blocks": [
        {
          "type": "paragraph",
          "content": "The volume of the processed audio after any effects or processing.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "anchor": {
        "id": 10561,
        "name": "wet-level",
        "previous_names": [
          "wet-level"
        ]
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```
