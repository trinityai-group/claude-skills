# Module: Get started with computer vision in Microsoft Foundry (get-started-vision-azure)

## Example applications
Defect detection on production lines, medical image support, retail shelf monitoring, autonomous vehicles.

## Image analysis with multimodal models
- Multimodal = accepts more than one data type (text + images, sometimes audio, video). "Vision-enabled GPT" or "GPT with vision" describes images, answers questions about them, reads charts, screenshots and documents, all in one prompt. Removes the need for a separate vision pipeline.
- Foundry catalog examples: GPT-4.1, 4.1-mini, 4.1-nano (general image Q&A, docs, charts); GPT-5 series such as 5.1 and 5.2 (enterprise and agent use, structured output, tools, long context); partner models including Anthropic's.
- Test: new Foundry portal playground, attach an image, ask. Then code it with the **Responses API**: one request with an `input_text` part and an `input_image` part (URL or base64 data URL). Pass your **deployment name** as `model`.

## Image generation
- Recommended start: **GPT-Image-1.5** (best quality, editing, consistency; branding and marketing). **GPT-Image-1** (general text-to-image, variations, editing; successor to DALL-E). **GPT-Image-1-Mini** (cheaper, faster, high volume or internal tools). Third-party option: **FLUX** from Black Forest Labs.
- Code: Responses API with `tools=[{"type": "image_generation"}]`, read the `image_generation_call` result, base64-decode, save PNG. Or the OpenAI Images API for generate and edit.
- Base64 = binary turned into text so it fits inside JSON or a URL.

## Video generation
- **Sora 2** (OpenAI): text to video, image to video, video to video remix, now with audio and targeted edits. Uses: marketing, concept trailers, education. More models from Fal in the catalog.
- Playground lets you set size and duration.
- REST, asynchronous because rendering is heavy (often 1 to 5 minutes): POST `/openai/v1/videos` with model, prompt, size, seconds > poll GET `/videos/{id}` until completed or failed > download `/videos/{id}/content`. Needs a supported region and a Sora deployment.

## Knowledge-check facts
- Multimodal model = understands more than one data type such as text and images.
- Generate images in code by sending prompts through the Responses API to a deployed image model.
- The `model` parameter takes your deployment name, not the base model name or resource name.
- Sora jobs are asynchronous because video generation is resource-intensive and slow.

Sources: https://learn.microsoft.com/en-us/training/modules/get-started-vision-azure/ (units 1 to 7)
These notes summarize Microsoft Learn content as of December 2026.
