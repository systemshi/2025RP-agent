import asyncio
from services.product_search_service import product_search_service

async def main():
    res = await product_search_service.search_products("男士 西装", page=1, page_size=5)
    text = product_search_service.format_product_display(res["items"], {"search_keyword":"男士西装"})
    print(text)
    print("Asterisks present:", "**" in text)
    print("Items:", res["count"])
    print("Keyword:", res["search_keyword"]) 
    print("First title:", (res["items"][0]["title"] if res["items"] else "NONE"))

if __name__ == "__main__":
    asyncio.run(main())
