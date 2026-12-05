# Module: Introduction to computer vision concepts (introduction-computer-vision)

## Task types (grocery checkout example)
- **Image classification**: one label for the whole image (apple, banana).
- **Object detection**: several objects, each with a label and a bounding box.
- **Semantic segmentation**: labels every pixel, so the outline is exact.
- **Contextual or multimodal analysis**: describes the scene and suggests tags ("a person eating an apple").

## What an image is to a computer
A grid of pixel numbers. Grayscale = one layer, 0 black to 255 white. Colour = three channels, red, green, blue. Resolution = width × height in pixels.

## Filters and convolution
A small grid of weights (a kernel, for example 3×3) slides across the image, multiplying and summing each patch into a new image. Different kernels blur, sharpen or find edges (the Laplace filter highlights edges). Edge pixels are padded.

## Convolutional neural networks (CNNs)
- Filters start random; training adjusts them so they extract the features that best predict the labels.
- Flow: filter layers make **feature maps** -> pooling shrinks them -> flatten -> fully connected network -> softmax gives a probability per class.
- Loss = gap between prediction and the true label; weights updated over many epochs.
- Object detection models build on CNN features plus regions of interest.

## Transformers for vision
- **Vision transformer (ViT)**: cuts the image into patches, turns each patch into a vector, and uses attention to learn how patches relate (hat features often appear near head features). It learns visual relationships without knowing the words.
- **Multimodal model**: combine a language encoder and a vision encoder trained on images with captions; **cross-modal attention** puts both in one shared space, so the model can describe new images and answer questions about them. The newest models also generate images.

## Knowledge-check facts
- Computer vision works on pixel values.
- CNN filters extract numeric features for the neural network (not cosmetic effects or compression).
- ViT = a model that uses attention over image patches to build contextual embeddings.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-computer-vision/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
