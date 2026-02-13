# Easy Discord Bot Builderによって作成されました！ 製作：@himais0giiiin
# Created with Easy Discord Bot Builder! created by @himais0giiiin!
# Optimized Version

import discord
from discord import app_commands
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

# Botの作成
bot = commands.Bot(command_prefix='!', intents=intents)

# ----------------------------

# --- ユーザー作成部分 ---

@bot.tree.command(name="spam", description="spam command")
async def spam_cmd(interaction: discord.Interaction):
    ctx = interaction
    user = interaction.user
    
    if 'ctx' in locals():
        if isinstance(ctx, discord.Interaction):
            await ctx.response.defer(ephemeral=True)
        elif isinstance(ctx, commands.Context):
            async with ctx.typing(): pass
    
    _ch_id = int((ctx.channel.id if "ctx" in locals() and hasattr(ctx, "channel") else "Unknown")) if str((ctx.channel.id if "ctx" in locals() and hasattr(ctx, "channel") else "Unknown")).isdigit() else 0
    _channel = bot.get_channel(_ch_id)
    if _channel:
        await _channel.send(content="")

# --------------------------

if __name__ == "__main__":
    # Token check
    print('\x1b[31m!!!!注意!!!! トークンを設定していない場合は、実行前にコードの最後にある"TOKEN"部分にトークンを記述してください。\x1b[0m')
    print('\x1b[31m!!!!Warning!!!! If you have not set a token, please set the token in the "TOKEN" section at the end of the code before running it.\x1b[0m')
    # トークン設定後は注意を削除しても問題ありません / After setting the token, you may safely remove this check.

    bot.run("TOKEN")
