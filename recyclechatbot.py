import discord
from discord.ext import commands
import random

# Enable message content intent
intents = discord.Intents.default()
intents.message_content = True

# Create the bot
bot = commands.Bot(command_prefix="$", intents=intents)

# Lookup table for recycling info (Dictionary)
recycling_guide = {
    "plastic bottle": "✅ Yep, recyclable. Empty it and give it a quick rinse.",
    "glass bottle": "✅ Recyclable. Take the lid off and rinse it out.",
    "cardboard": "✅ Yup!Recyclable. Flatten it so it doesn’t take up space.",
    "paper": "✅ Recyclable as long as it’s clean and dry.",
    "pizza box": "⚠️ Kinda. Clean parts = recycle. Greasy parts = trash 😬",
    "battery": "❌ Nope. Don’t toss this in recycling—use a battery drop-off.",
    "plastic bag": "❌ Not in the bin. Take it back to a grocery store instead.",
    "styrofoam": "❌ Big no. Most recycling places won’t take this."
}

# Lookup table for UNUSED items(Dictionary)
unused_guide = {
    "old clothes": "👕 If they still fit or look okay → donate. If not → textile recycling.",
    "old phone": "📱 Don’t trash it. Take it to an e-waste or electronics drop-off.",
    "old charger": "🔌 Recycle as e-waste. These don’t belong in the bin.",
    "old books": "📚 Donate, give them away, or recycle if they’re damaged.",
    "old shoes": "👟 Donate if wearable. Some stores recycle old shoes.",
    "broken headphones": "🎧 E-waste only. Please don’t toss these in recycling.",
    "old toys": "🧸 If they still work → donate. If broken → trash (most toys aren’t recyclable)."
}
# Event: Bot is ready to be tested

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# $hello command --> introduction message
@bot.command(name="hello")
async def hello(ctx):
    await ctx.send(
        "Yo 👋 I’m your recycling helper bot.\n Got a few commands to help you recycle!"
        " Type `$recycle <item>` and I’ll tell you what to do with it ♻️"
        " Type `$fact` for a random recycling fact.🧠"
        " Type `$unused <item>` to see if an unused item you have can be recycled.🧸"
        " Type `$tips` for a recycling tip.💡"
        " Type `$challenge` for a recycling challenge.😀"
        " Good luck out there, Eco-Hero!🦸 You make a big difference to the planet by recycling.🌍"
    )

# $bye command --> unfinished right now

# $recycle command --> tells user what items to recycle and whatnot to recycle
@bot.command(name="recycle")
async def recycle(ctx, *, item):
    item = item.lower()

    if item in recycling_guide:
        await ctx.send(
            f"♻️ **{item.title()}**\n"
            f"{recycling_guide[item]}"
        )
    else:
        await ctx.send(
            f"🤷 Not sure about **{item}** yet.\n"
            "Try stuff like: plastic bottle, cardboard, battery, or pizza box."
        )

# $fact command --> random recycling fun fact
@bot.command(name="fact")
async def fact(ctx):
    facts = [
        "Recycling one aluminum can saves enough energy to power your phone for hours 🔋📱",
        "Glass can be recycled forever and never wears out. Infinite loop glitch ♻️",
        "Plastic bags mess up recycling machines big time 😬",
        "Cardboard is one of the easiest things to recycle. Easy W.",
        "Most trash could’ve been recycled… but wasn’t 😔",
        "Rinsing recyclables helps way more than people think 🚿",
        "Recycling aluminum uses way less energy than making it from scratch ⚡",
        "Greasy food = trash. Clean food = recycle. Simple math 🧠"
    ]

    await ctx.send(f"🧠 **Fun Fact:** {random.choice(facts)}")

# $unused <item> command --> tells user what to do with unused items
@bot.command(name="unused", aliases=["old"])
async def unused(ctx, *, item):
    item = item.lower()

    if item in unused_guide:
        await ctx.send(
            f"🧹 **{item.title()}**\n"
            f"{unused_guide[item]}"
        )
    else:
        await ctx.send(
            f"🤔 Not sure what to do with **{item}**.\n"
            "Try stuff like: old clothes, old phone, old books, or old shoes."
        )

# $tips command --> gives user a random recycling tip
@bot.command(name="tips")
async def tips(ctx):
    tips_list = [
        "🗑️ Always rinse your recyclables before tossing them in the bin.",
        "📦 Flatten cardboard boxes to save space and help recycling centers.",
        "♻️ Separate items properly: plastic, paper, and glass in different bins.",
        "🛍️ Take plastic bags back to the grocery store; they ruin recycling machines.",
        "💡 Try reusing jars and bottles before recycling them.",
        "👕 Donate old clothes before considering textile recycling."
    ]
    await ctx.send(f"💡 **Pro tip:** {random.choice(tips_list)}")

# $challenge command --> gives user a random recycling challenge for the day
@bot.command(name="challenge")
async def challenge(ctx):
    challenges = [
        "♻️ Collect 5 plastic bottles today and recycle them properly.",
        "🗑️ Sort your trash and recycling bins at home correctly.",
        "🛍️ Bring 3 plastic bags to the grocery store recycling bin.",
        "📚 Donate one old book or magazine instead of trashing it."
    ]
    await ctx.send(f"🏆 **MISSION:** {random.choice(challenges)}")

# Running the bot with the token
bot.run("DISCORD BOT TOKEN")
