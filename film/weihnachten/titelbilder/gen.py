import sys,time,torch,json
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(4)
pipe=AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo",torch_dtype=torch.bfloat16,variant="fp16")
jobs=json.load(open(sys.argv[1]))
for j in jobs:
    t=time.time()
    img=pipe(prompt=j["prompt"],num_inference_steps=j.get("steps",4),guidance_scale=0.0,width=j.get("w",1024),height=j.get("h",576),generator=torch.Generator().manual_seed(j.get("seed",1))).images[0]
    img.save(j["out"]);print(j["out"],round(time.time()-t,1),"s",flush=True)
