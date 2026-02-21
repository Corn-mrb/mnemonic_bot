#!/usr/bin/env python3
"""
BIP-0039 니모닉 검색 Discord 봇
"""

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from data import get_mnemonic_data

# 환경변수 로드
load_dotenv()

# 설정
TOKEN = os.getenv('DISCORD_TOKEN')
PREFIX = os.getenv('BOT_PREFIX', '!')

# 봇 설정
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# 니모닉 데이터 로드
MNEMONIC_DATA = get_mnemonic_data()


@bot.event
async def on_ready():
    """봇 준비 완료 이벤트"""
    print(f'✅ {bot.user} 봇이 준비되었습니다!')
    print(f'📛 봇 이름: {bot.user.name}')
    print(f'🆔 봇 ID: {bot.user.id}')
    print(f'📡 서버 수: {len(bot.guilds)}')
    print('─' * 40)


def format_result(item):
    """검색 결과를 바이너리 동그라미 포함하여 포맷"""
    num = item['number']  # 1~2048
    binary = format(num, '012b')  # 12비트 바이너리
    circles = ' '.join('🟠' if b == '1' else '⚪' for b in binary)
    
    return (
        f"```\n{num}\n{item['english']}\n{item['korean']}\n```"
        f"{circles}"
    )


@bot.command(name='니모닉', aliases=['ㄴㅁㄴ', 'mnemonic', 'mn'])
async def mnemonic_search(ctx, *, query: str):
    """
    니모닉 검색 명령어
    
    사용법:
        !니모닉 20      (숫자로 검색)
        !니모닉 angle   (영어로 검색)
        !니모닉 각오    (한글로 검색)
    """
    query = query.strip()
    
    # 숫자 검색 (정확히 일치)
    if query.isdigit():
        num = int(query)
        if 1 <= num <= 2048:
            result = MNEMONIC_DATA[num - 1]
            await ctx.send(format_result(result))
        else:
            await ctx.send("❌ 1~2048 범위의 숫자를 입력하세요.")
        return
    
    # 영어/한글 검색 (정확히 일치)
    for item in MNEMONIC_DATA:
        if item['english'] == query.lower() or item['korean'] == query:
            await ctx.send(format_result(item))
            return
    
    await ctx.send("❌ 검색 결과가 없습니다. 정확한 단어를 입력하세요.")


@bot.command(name='니모닉도움', aliases=['ㄴㅁㄴ도움', 'mnhelp'])
async def mnemonic_help(ctx):
    """니모닉 봇 도움말"""
    embed = discord.Embed(
        title="🔐 니모닉 봇 도움말",
        description="BIP-0039 니모닉 단어를 검색합니다.",
        color=0x00ff88
    )
    embed.add_field(
        name="📝 사용법",
        value=f"```\n{PREFIX}니모닉 [검색어]\n{PREFIX}ㄴㅁㄴ [검색어]\n{PREFIX}mn [검색어]\n```",
        inline=False
    )
    embed.add_field(
        name="📌 예시",
        value=f"```\n{PREFIX}니모닉 20      → 20번 단어\n{PREFIX}니모닉 angle   → 영어로 검색\n{PREFIX}니모닉 각오    → 한글로 검색\n```",
        inline=False
    )
    embed.add_field(
        name="ℹ️ 참고",
        value="• 1~2048번까지 검색 가능\n• 정확한 단어를 입력하세요",
        inline=False
    )
    embed.set_footer(text="BIP-0039 Mnemonic Bot")
    
    await ctx.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    """명령어 에러 처리"""
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ 검색어를 입력하세요. 예: `{PREFIX}니모닉 20`")
    elif isinstance(error, commands.CommandNotFound):
        pass  # 존재하지 않는 명령어는 무시


if __name__ == '__main__':
    if not TOKEN:
        print("❌ 오류: DISCORD_TOKEN이 설정되지 않았습니다.")
        print("💡 .env 파일에 DISCORD_TOKEN을 설정하세요.")
        exit(1)
    
    bot.run(TOKEN)
