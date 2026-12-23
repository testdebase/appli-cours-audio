import asyncio, json, os, subprocess, wave, sys
import edge_tts
from lent import lent,RATE
V="fr-FR-HenriNeural"; D="tmp_seg"; os.makedirs(D,exist_ok=True)
pistes=json.load(open("segments.json")); sem=asyncio.Semaphore(8)
async def one(t,p):
    async with sem:
        for k in range(3):
            try:
                await edge_tts.Communicate(lent(t),V,rate=RATE).save(p); return
            except Exception as e: err=e; await asyncio.sleep(2)
        raise err
async def main():
    jobs=[one(t,f"{D}/{i:02d}_{j:03d}.mp3") for i,pl in enumerate(pistes) for j,(t,_) in enumerate(pl)]
    await asyncio.gather(*jobs)
asyncio.run(main())
def dec(p):
    w=p[:-4]+".wav"; subprocess.run(["afconvert","-f","WAVE","-d","LEI16@24000","-c","1",p,w],check=True)
    with wave.open(w) as f: return f.readframes(f.getnframes())
for i,pl in enumerate(pistes):
    data=b""
    for j,(_,pause) in enumerate(pl):
        data+=dec(f"{D}/{i:02d}_{j:03d}.mp3")+b"\0\0"*int(24000*pause/1000)
    w=f"{D}/piste_{i:02d}.wav"
    with wave.open(w,"wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(24000); f.writeframes(data)
    subprocess.run(["afconvert","-f","mp4f","-d","aac","-b","64000",w,f"app/audio/piste_{i:02d}.mp4"],check=True)
    print(i, round(len(data)/48000), "s", flush=True)
