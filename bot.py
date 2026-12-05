import discord 

class Client(discord.Client):
    async def on_ready(self):
        print(f'logged on as {self.user}!')

    async def on_message(self,message):
        print(f'message from {message.author}:{message.content}')

intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)
client.run('your token')