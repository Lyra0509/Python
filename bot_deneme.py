import discord
from discord.ext import commands
from config import token
import random,os
import requests
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def mem(ctx, kategori):
    
    rarity = random.choices(
        ["common", "rare"],
        weights=[80, 20]
    )[0]

    folder = f"images/{kategori}/{rarity}"

    liste = os.listdir(folder)

    with open(f"{folder}/{random.choice(liste)}", "rb") as f:
        picture = discord.File(f)

    await ctx.send(file=picture)

@bot.command()
async def waste(ctx):
    await ctx.send("Hoşgeldin! Atıklar ile ilgili bilmek istediğin kategori nedir? Pil - " \
    "Plastik - Kağıt - Metal - Yiyecek atıkları")

@bot.command()
async def battery(ctx):
    await ctx.send("Pil atıklar ile ilgili birkaç bilgi. Pillerin doğada yok olma " \
    "süresi 100 ila 500 yıl arasındadır. Pişlerin içinde kurşun,cıva ve kadmiyum gibi ağır metaller bulunur." \
    "Bu maddeler toprağa ve suya karışabilir. Mesela zararlarına örnek olarak bitkilerin büyümesi ya da içindeki yararlı maddeleri öldürebilir." \
    "Aynı çekilde su kaynaklarına karışırsa suda yaşayan canlıların zehirlenmesi gibi sorunlara yol açabilir." \
    "bir balık yediğimizi düşünelim ve bu balık daha önce su kirliliğinde yaşamış bir balık olsun balığın yediği şeylere karışan cıva o balığı yediğimizde bizim de vücudumuza geçebilir.")

@bot.command()
async def plastic(ctx):
    await ctx.send("Plastik atıklarının doğada kaybolma süresi 400 ila 1000 yıl arasındadır." \
    "Bu sürenin uzun olmasının sebebi plastiklerin çok yavaş parçalanıp mikroplastik hale gelmeleridir." \
    "Doğadaki bir çok canlı bu parçalanmış plastikleri yemek sanıp yiyebilir ve buda canlıların sağlığının zarar görmesine sebep olabilir." \
    "")

@bot.command()
async def metal(ctx):
    await ctx.send("Metaller doğada 50 ila 200 yıl arasında kaybolur. metaller atıklar zamanla paslanarak doğaya karışabilir ve toprağı kirletebilir." \
    "Ancak metal atıkların geri dönüşümü plastik ve pil kadar zor değildir bu yüzden kolay geri gönüştürülebilir.")

@bot.command()
async def food(ctx):
    await ctx.send("Organik atıklar doğada bir kaç hafta içinde yok olabilir. Meyve ve yemek atıkları çürüyerek doğadan kaybolurlar." \
    "Bu çürümele ve toprağa karışma olayı zaman zaman olumlu olarak düşünülebilir ama bu çürüme sonucunda zararlı olan bakterilerin de çoğalmasına neden olabilir." \
    "Organik atıklar doğru şekilde ayrıştırıldığında çevreye zarar vermez ve faydalı olur.")

bot.run(token)