import asyncio,json,edge_tts
from lent import lent,RATE
o=json.load(open("blocs.json"));sem=asyncio.Semaphore(8)
async def one(k,t):
    async with sem:
        for _ in range(3):
            try: await edge_tts.Communicate(lent(t),"fr-FR-HenriNeural",rate=RATE).save(f"app/voix/{k}.mp3"); return
            except Exception: await asyncio.sleep(2)
        print("KO",k)
async def m(): await asyncio.gather(*[one(k,t) for k,t in o])
asyncio.run(m())
