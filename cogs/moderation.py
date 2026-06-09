"""
Cog: Moderation
Standard mod commands with a Lobotomy Corp flavor.
"""

import discord
from discord.ext import commands


class Moderation(commands.Cog):
    """Facility security and personnel management."""

    def __init__(self, bot):
        self.bot = bot

    # ── !kick ──────────────────────────────────────────────────────────────
    @commands.command(name="kick")
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason: str = "No reason provided."):
        """Kick a member from the server."""
        await member.kick(reason=reason)
        embed = discord.Embed(
            title="🦺 Personnel Removal",
            description=f"**{member.display_name}** has been escorted out of the facility.",
            color=0xFF8800
        )
        embed.add_field(name="Reason", value=reason)
        embed.set_footer(text=f"Action by: {ctx.author.display_name}")
        await ctx.send(embed=embed)

    # ── !ban ───────────────────────────────────────────────────────────────
    @commands.command(name="ban")
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason: str = "No reason provided."):
        """Permanently ban a member."""
        await member.ban(reason=reason)
        embed = discord.Embed(
            title="🚫 Permanent Termination",
            description=f"**{member.display_name}** has been permanently removed from the facility.",
            color=0xFF0000
        )
        embed.add_field(name="Reason", value=reason)
        embed.set_footer(text=f"Authorized by: {ctx.author.display_name}")
        await ctx.send(embed=embed)

    # ── !unban ─────────────────────────────────────────────────────────────
    @commands.command(name="unban")
    @commands.has_permissions(ban_members=True)
    async def unban(self, ctx, *, member_name: str):
        """Unban a user by their name#discriminator."""
        banned_users = [entry async for entry in ctx.guild.bans()]
        for ban_entry in banned_users:
            user = ban_entry.user
            if str(user) == member_name or user.name == member_name:
                await ctx.guild.unban(user)
                embed = discord.Embed(
                    title="✅ Reinstatement Approved",
                    description=f"**{user.display_name}** has been reinstated to the facility.",
                    color=0x00FF88
                )
                embed.set_footer(text=f"Authorized by: {ctx.author.display_name}")
                await ctx.send(embed=embed)
                return
        await ctx.send(f"❌ Could not find banned user: `{member_name}`")

    # ── !mute ──────────────────────────────────────────────────────────────
    @commands.command(name="mute")
    @commands.has_permissions(moderate_members=True)
    async def mute(self, ctx, member: discord.Member, duration: int = 10, *, reason: str = "No reason provided."):
        """
        Timeout a member.
        Usage: !mute @user <minutes> <reason>
        Default: 10 minutes
        """
        import datetime
        until = discord.utils.utcnow() + datetime.timedelta(minutes=duration)
        await member.timeout(until, reason=reason)

        embed = discord.Embed(
            title="🔇 Communication Suppressed",
            description=f"**{member.display_name}** has been silenced for `{duration}` minute(s).",
            color=0xFFFF00
        )
        embed.add_field(name="Reason", value=reason)
        embed.set_footer(text=f"Authorized by: {ctx.author.display_name}")
        await ctx.send(embed=embed)

    # ── !unmute ────────────────────────────────────────────────────────────
    @commands.command(name="unmute")
    @commands.has_permissions(moderate_members=True)
    async def unmute(self, ctx, member: discord.Member):
        """Remove a timeout from a member."""
        await member.timeout(None)
        embed = discord.Embed(
            title="🔊 Communication Restored",
            description=f"**{member.display_name}** may speak again.",
            color=0x00FF88
        )
        await ctx.send(embed=embed)

    # ── !purge ─────────────────────────────────────────────────────────────
    @commands.command(name="purge")
    @commands.has_permissions(manage_messages=True)
    async def purge(self, ctx, amount: int = 10):
        """Delete the last N messages (default 10, max 100)."""
        amount = min(amount, 100)
        deleted = await ctx.channel.purge(limit=amount + 1)  # +1 to include the command message
        msg = await ctx.send(f"🗑️ Cleared `{len(deleted) - 1}` messages from the record.")
        await msg.delete(delay=4)


async def setup(bot):
    await bot.add_cog(Moderation(bot))
