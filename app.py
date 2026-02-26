import os
import torch
from diffusers import StableDiffusionPipeline

MODEL_ID = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float32,
    use_auth_token=os.getenv("HF_TOKEN")
)

pipe = pipe.to("cpu")

prompt = "a futuristic robot editing images on a computer desk"

image = pipe(prompt, num_inference_steps=20).images[0]
image.save("output.png")

print("IMAGE GENERATED SUCCESSFULLY")
