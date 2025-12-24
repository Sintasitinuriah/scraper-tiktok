from TikTokApi import TikTokApi
import asyncio
import os
import csv

video_id = 7543556637768846597
ms_token = os.environ.get("ms_token", None)  # Set your own ms_token

async def get_comments():
    async with TikTokApi() as api:
        await api.create_sessions(
            ms_tokens=[ms_token], num_sessions=1, sleep_after=3, browser=os.getenv("TIKTOK_BROWSER", "chromium"), headless=False
        )
        video = api.video(id=video_id)

        # Buka file CSV untuk menyimpan data
        with open("demoagustus.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            # Tulis header
            writer.writerow(["Comment ID", "Username", "Comment Text"])

            # Ambil komentar dan simpan ke CSV
            async for comment in video.comments(count=2000):
                writer.writerow([
                    comment.id, 
                    comment.author.username, 
                    comment.text
                ])
                print(f"Saved: {comment.text}")

if __name__ == "__main__":
    asyncio.run(get_comments())
