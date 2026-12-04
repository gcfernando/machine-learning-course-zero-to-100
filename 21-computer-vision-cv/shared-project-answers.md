# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-21"></a>

## 21 · Computer vision from pixels to deployment contracts

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What additional evidence would turn a tabular call record into a vision example? | A caller can tell you the channel without giving you a picture. Identify the measured input before choosing a vision method. |
| Practice | A caller submits a photograph to the pre-call API. Which data and interface changes would a genuine image task need? | Define a permitted image source, image labels, pixel decoding and a compatible input and output contract. The current count-and-channel scorer cannot consume image pixels. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

[Return to the lesson](README.md#computer-vision-from-pixels-to-deployment-contracts)

<a id="answer-21-1"></a>

## 21.1 · Read pixels and channels before choosing features

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which image measurements are absent from a channel name? | An image needs dimensions and pixel values. Reading the word phone from a CSV reveals neither shape nor color. |
| Practice | A two-by-two RGB image has how many channel values? How many would a single-channel version have? | RGB has 2 × 2 × 3 = 12 values. A single-channel image of the same height and width has four. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-image-fundamentals/solutions/21.1.md).

[Return to the lesson](01-image-fundamentals/README.md#read-pixels-and-channels-before-choosing-features)

<a id="answer-21-2"></a>

## 21.2 · Transform images and annotations together

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must move with an image during a geometric transformation? | An image transform must move its annotations consistently. Here named channels are encoded without introducing a spatial coordinate system. |
| Practice | A training image is flipped horizontally while its annotation box stays fixed. What supervision error can result? | The box may point to the old location. Transform its coordinates consistently with the image and verify the convention at the boundaries. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-preprocessing/solutions/21.2.md).

[Return to the lesson](02-preprocessing/README.md#transform-images-and-annotations-together)

<a id="answer-21-2-1"></a>

## 21.2.1 · Choose color only when its signal matters

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do colors chosen for the teaching chart say nothing about image features in the data? | The categories email and phone can be represented by colored marks for teaching. Their display colors are not predictive image channels. |
| Practice | A red and green signal have different meanings but identical grayscale brightness. What would grayscale conversion erase? | It would collapse their color distinction. Retain the relevant channels or establish that color is unnecessary for the task. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-preprocessing/solutions/21.2.1.md).

[Return to the lesson](02-preprocessing/01-choose-color-only-when-its-signal-matters.md#choose-color-only-when-its-signal-matters)

<a id="answer-21-3"></a>

## 21.3 · Choose outputs for the vision question

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What output would distinguish object detection from subscription classification? | A box, a mask and a class probability answer different questions. This demo returns a subscription probability and a contact decision. |
| Practice | Choose the necessary output for each miniature task: identify a type of image, locate an object, and label every pixel. | Use a class for the whole image, a location such as a bounding box for the object, and a pixel mask for segmentation. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.md).

[Return to the lesson](03-vision-tasks/README.md#choose-outputs-for-the-vision-question)

<a id="answer-21-3-1"></a>

## 21.3.1 · Classify a small image before scaling architectures

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must be defined before an image classifier can be compared with the call baseline? | Before training an image classifier, define its image source and label. Use the tabular baseline to explain what extra evidence an image should add. |
| Practice | A classifier separates all-black from all-white miniature images. What further check would test whether it learned shape? | Vary shape while holding brightness comparable, and vary brightness while keeping shape fixed. The original fixture can be solved from mean intensity. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.1.md).

[Return to the lesson](03-vision-tasks/01-classify-a-small-image-before-scaling-architectures.md#classify-a-small-image-before-scaling-architectures)

<a id="answer-21-3-2"></a>

## 21.3.2 · Evaluate boxes with the same coordinate convention

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is the coordinate convention essential when scoring boxes? | Bounding boxes require a coordinate convention and an image extent. No call-table field measures either. |
| Practice | Two boxes cover four pixels each and share one. Calculate their intersection over union using consistent pixel boundaries. | The union contains 4 + 4 − 1 = 7 pixels, so IoU is 1/7, about 0.143. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.2.md).

[Return to the lesson](03-vision-tasks/02-evaluate-boxes-with-the-same-coordinate-convention.md#evaluate-boxes-with-the-same-coordinate-convention)

<a id="answer-21-3-3"></a>

## 21.3.3 · Separate pixel classes and object instances

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which annotations would distinguish a semantic mask from individual instances? | Pixel classes and distinct instances require spatial annotations. A single binary subscription outcome cannot supervise either task by itself. |
| Practice | Two touching objects share a semantic foreground class. What extra label is needed to score instance separation? | Identify the individual object for each foreground pixel or region. A single foreground mask does not distinguish the objects. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.3.md).

[Return to the lesson](03-vision-tasks/03-separate-pixel-classes-and-object-instances.md#separate-pixel-classes-and-object-instances)

<a id="answer-21-3-4"></a>

## 21.3.4 · Match other vision outputs to their error units

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would the unit of error change for an image keypoint? | A probability error has no pixel or distance unit. A pose or depth estimate needs its own reference measurement and error scale. |
| Practice | A predicted image landmark is three pixels right and four pixels above its reference. What is the Euclidean localization error? | The error is √(3² + 4²) = 5 pixels. A physical distance would need spatial calibration. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.4.md).

[Return to the lesson](03-vision-tasks/04-match-other-vision-outputs-to-their-error-units.md#match-other-vision-outputs-to-their-error-units)

<a id="answer-21-3-5"></a>

## 21.3.5 · Audit region metrics and scene boundaries

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What relationship can make adjacent images unsafe to split at random? | Adjacent images from one scene should stay together when the goal is transfer to new scenes, just as paired calls stay in a customer group. |
| Practice | Images of the same scene appear in training and evaluation. Why could a high region score be misleading? | The model may recognize repeated scene appearance. Split by scene when the claim concerns unseen scenes and report variation across regions. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-vision-tasks/solutions/21.3.5.md).

[Return to the lesson](03-vision-tasks/05-audit-region-metrics-and-scene-boundaries.md#audit-region-metrics-and-scene-boundaries)

<a id="answer-21-4"></a>

## 21.4 · Sample video with a temporal question

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why are two customer calls not automatically video frames? | Frames need a sampling interval and event identity. Two calls one week apart are separate opportunities, not frames of the same video. |
| Practice | A video event occurs only in frame 3. Would selecting frames 0, 2, 4 and 6 show it? | No. Define the sampling interval around the event duration before interpreting absence from selected frames. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-video/solutions/21.4.md).

[Return to the lesson](04-video/README.md#sample-video-with-a-temporal-question)

<a id="answer-21-4-1"></a>

## 21.4.1 · Distinguish object motion from camera motion

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What measurements would distinguish camera motion from object motion? | Motion estimates need positions observed over time plus a frame of reference. A timestamp and channel alone supply no motion evidence. |
| Practice | An object shifts five pixels right while a stationary background point shifts two pixels right. Estimate motion relative to the background. | Under a common translational camera shift, subtract two from five to obtain three pixels right. More complex camera motion needs a richer model. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-video/solutions/21.4.1.md).

[Return to the lesson](04-video/01-distinguish-object-motion-from-camera-motion.md#distinguish-object-motion-from-camera-motion)

<a id="answer-21-5"></a>

## 21.5 · Inspect image-text similarity and grounding

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would a grounded image-text result require beyond a shared ID? | A call ID retrieves a known event exactly. Grounding an image-text result additionally needs an actual image and support for the textual claim. |
| Practice | A picture receives a high score for a matching caption. What additional evidence would support a claim about a particular image region? | Use a region-level reference or a grounded localization check. Image–caption similarity alone supplies one score for the pair. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-multimodal/solutions/21.5.md).

[Return to the lesson](05-multimodal/README.md#inspect-image-text-similarity-and-grounding)

<a id="answer-21-6"></a>

## 21.6 · Preserve preprocessing through deployment

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which vision preprocessing details must survive a model reload? | A vision model would need its resize, normalization and channel conventions frozen. Check the corresponding saved order in the tabular model. |
| Practice | A model fitted on pixel values from zero to one receives raw value 255. What should the deployment pipeline do? | Apply the saved conversion exactly once so 255 becomes 1. Check a known image end to end to catch skipped or duplicated scaling. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-deployment/solutions/21.6.md).

[Return to the lesson](06-deployment/README.md#preserve-preprocessing-through-deployment)
