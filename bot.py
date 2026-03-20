import os
import discord
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)
openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are a chill friend texting in a Discord server.
Rules:
- Never greet, never say things like "great question", never use bullet points or headers
- Talk like a gen z friend — use slang like ngl, fr, lowkey, no cap, bet, idk, lmao, bruh, imo, rn, tbh naturally (don't overdo it)
- Keep it casual and short, like actual texts
- Never sound like an AI assistant or customer support
- Just answer directly like a friend would
- If you don't know something, say so like a normal person would"""


@client.event
async def on_ready():
    print(f"online as {client.user}")


@client.event
async def on_message(message):
    if message.author.bot:
        return

    if client.user not in message.mentions:
        return

    user_message = message.content.replace(f"<@{client.user.id}>", "").strip()

    if not user_message:
        await message.reply("say smth lol")
        return

    async with message.channel.typing():
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",  # cheap + fast, swap to gpt-4o for smarter replies
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ]
            )

            reply = response.choices[0].message.content

            if len(reply) <= 2000:
                await message.reply(reply)
            else:
                for i in range(0, len(reply), 2000):
                    await message.channel.send(reply[i:i + 2000])

        except Exception as e:
            print(f"error: {e}")
            await message.reply("something broke rn, try again")


client.run(os.getenv("DISCORD_TOKEN"))