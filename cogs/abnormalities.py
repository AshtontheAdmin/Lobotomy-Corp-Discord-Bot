"""
Cog: Abnormalities
Lobotomy Corporation-themed minigame commands.
"""

import discord
from discord.ext import commands
from discord import app_commands
import asyncio

from data.abnormalities import (
    ABNORMALITIES, RISK_COLORS, get_abnormality,
    all_abnormality_keys, random_abnormality_key, work_result
)
from data.storage import get_player, update_player, get_leaderboard

WORK_COOLDOWN = 60  # seconds between work sessions


class Abnormalities(commands.Cog):
    """Lobotomy Corp facility management minigame."""

    def __init__(self, bot):
        self.bot = bot
        self._work_cooldowns: dict[int, bool] = {}

    # ── /facility ──────────────────────────────────────────────────────────
    @commands.command(name="facility")
    async def facility(self, ctx):
        """Show your current facility status and assigned abnormality."""
        player = get_player(ctx.author.id)
        abn_key = player.get("assigned_abnormality")

        embed = discord.Embed(
            title=f"📋 {ctx.author.display_name}'s Facility Status",
            color=0x2b2d31
        )
        embed.add_field(name="⚡ Energy Collected", value=str(player["energy"]), inline=True)
        embed.add_field(name="🔬 Work Sessions", value=str(player["works"]), inline=True)
        embed.add_field(name="💀 Agent Deaths", value=str(player["deaths"]), inline=True)

        if abn_key and abn_key in ABNORMALITIES:
            abn = ABNORMALITIES[abn_key]
            embed.add_field(
                name="🔒 Assigned Abnormality",
                value=f"{abn['emoji']} **{abn['name']}** `[{abn['risk']}]`",
                inline=False
            )
            embed.color = RISK_COLORS[abn["risk"]]
        else:
            embed.add_field(
                name="🔒 Assigned Abnormality",
                value="None — use `!assign` to get one.",
                inline=False
            )

        embed.set_footer(text="Lobotomy Corporation Facility Manager")
        await ctx.send(embed=embed)

    # ── !assign ────────────────────────────────────────────────────────────
    @commands.command(name="assign")
    async def assign(self, ctx, abnormality_name: str = None):
        """
        Assign yourself an abnormality to manage.
        Usage: !assign            → random assignment
               !assign <name>     → assign specific one (e.g. !assign big_bird)
        """
        player = get_player(ctx.author.id)

        if abnormality_name:
            key = abnormality_name.lower().replace(" ", "_")
            if key not in ABNORMALITIES:
                keys_list = ", ".join(f"`{k}`" for k in all_abnormality_keys())
                await ctx.send(f"❌ Unknown abnormality. Valid options:\n{keys_list}")
                return
        else:
            key = random_abnormality_key()

        abn = ABNORMALITIES[key]
        update_player(ctx.author.id, assigned_abnormality=key)

        embed = discord.Embed(
            title="📁 ABNORMALITY ASSIGNMENT",
            description=f"**{ctx.author.display_name}** has been assigned to manage:",
            color=RISK_COLORS[abn["risk"]]
        )
        embed.add_field(
            name=f"{abn['emoji']} {abn['name']}",
            value=f"**Risk Level:** `{abn['risk']}`\n{abn['description']}",
            inline=False
        )
        embed.set_footer(text="Use !work to begin a work session.")
        await ctx.send(embed=embed)

    # ── !work ──────────────────────────────────────────────────────────────
    @commands.command(name="work")
    async def work(self, ctx):
        """Send your agent to work on your assigned abnormality."""
        player = get_player(ctx.author.id)
        abn_key = player.get("assigned_abnormality")

        if not abn_key or abn_key not in ABNORMALITIES:
            await ctx.send("❌ You don't have an assigned abnormality. Use `!assign` first.")
            return

        if self._work_cooldowns.get(ctx.author.id):
            await ctx.send(f"⏳ Your agent is still recovering. Wait `{WORK_COOLDOWN}s` between sessions.")
            return

        abn = ABNORMALITIES[abn_key]
        result = work_result(abn_key)

        # Apply cooldown
        self._work_cooldowns[ctx.author.id] = True
        asyncio.get_event_loop().call_later(
            WORK_COOLDOWN,
            lambda: self._work_cooldowns.update({ctx.author.id: False})
        )

        # Update stats
        new_energy = player["energy"] + result["energy"]
        new_works = player["works"] + 1
        new_deaths = player["deaths"] + (0 if result["success"] else 1)
        update_player(ctx.author.id, energy=new_energy, works=new_works, deaths=new_deaths)

        # Build embed
        color = RISK_COLORS[abn["risk"]] if result["success"] else 0x8B0000
        embed = discord.Embed(
            title=f"{'✅ Work Complete' if result['success'] else '💀 Work Session Failed'}",
            description=f"*{result['flavor']}*",
            color=color
        )
        embed.add_field(name="Abnormality", value=f"{abn['emoji']} {abn['name']} `[{abn['risk']}]`", inline=True)
        embed.add_field(name="⚡ Energy Gained", value=str(result["energy"]), inline=True)
        embed.add_field(name="📊 Total Energy", value=str(new_energy), inline=True)

        if not result["success"]:
            embed.add_field(
                name="⚠️ Incident Report",
                value="An agent was lost during this work session. The Manager has been notified.",
                inline=False
            )

        embed.set_footer(text=f"Next session available in {WORK_COOLDOWN}s")
        await ctx.send(embed=embed)

    # ── !suppress ──────────────────────────────────────────────────────────
    @commands.command(name="suppress")
    async def suppress(self, ctx):
        """Attempt to suppress a breaching abnormality (flavour event)."""
        player = get_player(ctx.author.id)
        abn_key = player.get("assigned_abnormality")

        if not abn_key or abn_key not in ABNORMALITIES:
            await ctx.send("❌ No abnormality assigned. Nothing to suppress.")
            return

        abn = ABNORMALITIES[abn_key]

        embed = discord.Embed(
            title="🚨 SUPPRESSION PROTOCOL INITIATED",
            color=0xFF0000
        )
        embed.add_field(
            name="⚠️ Breach Event",
            value=abn["breach_flavor"],
            inline=False
        )
        msg = await ctx.send(embed=embed)

        await asyncio.sleep(3)

        embed2 = discord.Embed(
            title="✅ SUPPRESSION COMPLETE",
            description=abn["suppress_flavor"],
            color=RISK_COLORS[abn["risk"]]
        )
        await msg.edit(embed=embed2)

    # ── !abnormalities ─────────────────────────────────────────────────────
    @commands.command(name="abnormalities", aliases=["abns"])
    async def list_abnormalities(self, ctx):
        """List all available abnormalities."""
        embed = discord.Embed(
            title="📚 Abnormality Compendium",
            description="All known containment subjects:",
            color=0x2b2d31
        )
        for key, abn in ABNORMALITIES.items():
            embed.add_field(
                name=f"{abn['emoji']} {abn['name']} `[{abn['risk']}]`",
                value=f"ID: `{key}` — {abn['description']}",
                inline=False
            )
        embed.set_footer(text="Use !assign <id> to manage one.")
        await ctx.send(embed=embed)

    # ── !leaderboard ───────────────────────────────────────────────────────
    @commands.command(name="leaderboard", aliases=["lb"])
    async def leaderboard(self, ctx):
        """Show the top energy collectors in the facility."""
        board = get_leaderboard(10)
        if not board:
            await ctx.send("No data yet. Use `!work` to start collecting energy!")
            return

        embed = discord.Embed(
            title="🏆 Facility Leaderboard — Top Agents",
            color=0xFFD700
        )
        medals = ["🥇", "🥈", "🥉"]
        lines = []
        for i, (uid, data) in enumerate(board):
            medal = medals[i] if i < 3 else f"`#{i+1}`"
            try:
                user = await self.bot.fetch_user(int(uid))
                name = user.display_name
            except Exception:
                name = f"Agent #{uid[-4:]}"
            lines.append(f"{medal} **{name}** — ⚡ {data['energy']} energy")

        embed.description = "\n".join(lines)
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Abnormalities(bot))
