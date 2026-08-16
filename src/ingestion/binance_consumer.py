import asyncio
import json
import websockets

BINANCE_WS_URL = "wss://stream.binance.com:9443/ws/btcusdt@ticker"


async def consume_binance_stream():
    async with websockets.connect(BINANCE_WS_URL) as websocket:
        print("Conectado ao stream da Binance. Aguardando dados...\n")

        async for message in websocket:
            try:
                data = json.loads(message)

                symbol = data["s"]
                price = float(data["c"])
                change_percent = float(data["P"])
                volume = float(data["v"])

                print(f"[{symbol}] Preço: {price} | Variação 24h: {change_percent}% | Volume: {volume}")

            except (KeyError, ValueError, TypeError) as e:
                print(f" Mensagem inválida ou incompleta, ignorando. Detalhe: {e}")
                print(f" Conteúdo bruto: {message}")


if __name__ == "__main__":
    asyncio.run(consume_binance_stream())