"""
Cog: Fun
Lobotomy Corporation-themed fun commands.
"""

import discord
from discord.ext import commands
import random


LORE_QUOTES = [
    "\"The fear of death is worse than death itself.\" — The Manager",
    "\"Don't avert your eyes. Look at it. Remember it.\" — Facility Manual, Chapter 1",
    "\"Energy is neither created nor destroyed. Only transformed.\" — Cogito Report",
    "\"Abnormalities are not monsters. They are mirrors.\"",
    "\"A good manager knows when to let an agent go.\"",
    "\"The facility never sleeps. Neither should you.\"",
    "\"Knowledge, Instinct, Insight, Attachment, Repression — these are the tools of survival.\"",
    "\"There is no escaping the work. Only better ways to survive it.\"",
    "\"Every day in the facility is a gift. Some gifts are more dangerous than others.\"",
    "\"The abnormalities do not hate you. They simply are.\"",
]

RISK_DESCRIPTIONS = {
    "ZAYIN": "🟢 **ZAYIN** — Minimal threat. Even new clerks can handle these... usually.",
    "TETH": "🟡 **TETH** — Moderate threat. Caution advised. These can bite.",
    "HE": "🟠 **HE** — High threat. Experienced agents only. Casualties likely.",
    "WAW": "🔴 **WAW** — Severe threat. Only our best agents dare approach.",
    "ALEPH": "🚨 **ALEPH** — Existential threat. If it breaches, pray.",
}

class Fun(commands.Cog):
    """Facility entertainment and information."""

    def __init__(self, bot):
        self.bot = bot

    # ── !quote ─────────────────────────────────────────────────────────────
    @commands.command(name="quote")
    async def quote(self, ctx):
        """Receive a piece of facility wisdom."""
        q = random.choice(LORE_QUOTES)
        embed = discord.Embed(
            description=f"📖 *{q}*",
            color=0x9b59b6
        )
        embed.set_footer(text="Lobotomy Corporation Archives")
        await ctx.send(embed=embed)

    # ── !risklevel ─────────────────────────────────────────────────────────
    @commands.command(name="risklevel", aliases=["risk"])
    async def risk_level(self, ctx, level: str = None):
        """Explain a risk level. Usage: !risklevel HE"""
        if level:
            level = level.upper()
            if level in RISK_DESCRIPTIONS:
                await ctx.send(RISK_DESCRIPTIONS[level])
            else:
                await ctx.send("❌ Unknown risk level. Valid: `ZAYIN`, `TETH`, `HE`, `WAW`, `ALEPH`")
        else:
            embed = discord.Embed(
                title="⚠️ Threat Classification System",
                description="\n\n".join(RISK_DESCRIPTIONS.values()),
                color=0xFF4400
            )
            await ctx.send(embed=embed)

    # ── !roll ──────────────────────────────────────────────────────────────
    @commands.command(name="roll")
    async def roll(self, ctx, dice: str = "1d6"):
        """
        Roll dice. Usage: !roll 2d20
        """
        try:
            parts = dice.lower().split("d")
            num = int(parts[0]) if parts[0] else 1
            sides = int(parts[1])
            if num < 1 or num > 20 or sides < 2 or sides > 100:
                raise ValueError
        except (ValueError, IndexError):
            await ctx.send("❌ Invalid format. Use e.g. `!roll 2d20` (1–20 dice, 2–100 sides).")
            return

        rolls = [random.randint(1, sides) for _ in range(num)]
        total = sum(rolls)

        embed = discord.Embed(
            title=f"🎲 Dice Roll — {dice}",
            color=0x5865F2
        )
        if num > 1:
            embed.add_field(name="Rolls", value=" + ".join(str(r) for r in rolls), inline=False)
        embed.add_field(name="Total", value=str(total), inline=True)
        await ctx.send(embed=embed)

    # ── !8ball ─────────────────────────────────────────────────────────────
    @commands.command(name="8ball")
    async def eight_ball(self, ctx, *, question: str):
        """Ask the facility oracle a question."""
        responses = [
            "The abnormalities have foreseen it. Yes.",
            "The Sephirot recommends against it.",
            "Energy readings are unclear. Try again.",
            "Absolutely not. The Manager forbids it.",
            "The answer lies deeper in the facility. Yes.",
            "Cogito suggests it is unlikely.",
            "Focus your instinct. The answer is yes.",
            "All signs point to suffering. But yes.",
            "The facility has no record of such an outcome. No.",
            "Against all odds — yes.",
        ]
        embed = discord.Embed(color=0x2b2d31)
        embed.add_field(name="🔮 Question", value=question, inline=False)
        embed.add_field(name="🌀 Oracle Speaks", value=random.choice(responses), inline=False)
        await ctx.send(embed=embed)

    # ── !ping ──────────────────────────────────────────────────────────────
    @commands.command(name="ping")
    async def ping(self, ctx):
        """Check facility uptime."""
        latency = round(self.bot.latency * 1000)
        embed = discord.Embed(
            title="📡 Facility Systems Check",
            description=f"All systems operational. Latency: `{latency}ms`",
            color=0x00FF88 if latency < 200 else 0xFF8800
        )
        await ctx.send(embed=embed)

    # ── !roleinfo ──────────────────────────────────────────────────────────
    @commands.command(name="roleinfo")
    async def roleinfo(self, ctx, *, role: discord.Role):
        """Get info about a role."""
        embed = discord.Embed(
            title=f"Role: {role.name}",
            color=role.color
        )
        embed.add_field(name="ID", value=str(role.id), inline=True)
        embed.add_field(name="Members", value=str(len(role.members)), inline=True)
        embed.add_field(name="Mentionable", value=str(role.mentionable), inline=True)
        embed.add_field(name="Hoisted", value=str(role.hoist), inline=True)
        await ctx.send(embed=embed)

    # ── !serverinfo ────────────────────────────────────────────────────────
    @commands.command(name="serverinfo")
    async def serverinfo(self, ctx):
        """Display facility (server) information."""
        guild = ctx.guild
        embed = discord.Embed(
            title=f"🏢 {guild.name} — Facility Report",
            color=0x2b2d31
        )
        embed.add_field(name="Members", value=str(guild.member_count), inline=True)
        embed.add_field(name="Channels", value=str(len(guild.channels)), inline=True)
        embed.add_field(name="Roles", value=str(len(guild.roles)), inline=True)
        embed.add_field(name="Owner", value=str(guild.owner), inline=True)
        embed.add_field(name="Created", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Fun(bot))
