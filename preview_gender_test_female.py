import asyncio
from services.product_search_service import product_search_service

async def main():
    res = await product_search_service.search_products("女士 连衣裙", page=1, page_size=5)
    text = product_search_service.format_product_display(res["items"], {"search_keyword":"女士连衣裙"})
    print(text)
    print("Asterisks present:", "**" in text)
    if res["items"]:
        print("First title:", res["items"][0]["title"]) 

if __name__ == "__main__":
    asyncio.run(main())
